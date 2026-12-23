#!/usr/bin/env python3
"""
BurraTV Catalog Builder v1.0
Fusionne :
  1. TDTChannels (tv.json + secours tv.m3u8)
  2. IPTV-org Espagne (es.m3u)
  3. Free-TV/IPTV Espagne (playlist_spain.m3u8)
  4. Chaînes prioritaires BurraTV (Extremadura TV, TV Galicia, Andalucía TV...)
  5. Résolution automatique YouTube Live 24/7 (sans clé API)

Génère automatiquement :
  - docs/data/burratv_catalog.json
  - docs/burratv.m3u
  - android/app/src/main/assets/burratv_fallback.json
"""

import json
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional
import requests

ROOT = Path(__file__).resolve().parent.parent
PRIORITY_FILE = ROOT / "core" / "priority_channels.json"
DOCS_DIR = ROOT / "docs"
DATA_DIR = DOCS_DIR / "data"
ANDROID_FALLBACK = ROOT / "android" / "app" / "src" / "main" / "assets" / "burratv_fallback.json"

TDT_JSON_URL = "https://www.tdtchannels.com/lists/tv.json"
TDT_M3U_URL = "https://www.tdtchannels.com/lists/tv.m3u8"
IPTV_ORG_ES_URL = "https://iptv-org.github.io/iptv/countries/es.m3u"
FREE_TV_ES_URL = "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_spain.m3u8"
EPG_URL = "https://www.tdtchannels.com/epg/TV.xml.gz"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/130.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "es-ES,es;q=0.9,fr;q=0.8",
}

KNOWN_GEO_ES_KEYWORDS = [
    "la 1", "la 2", "tdp", "teledeporte", "clan",
    "antena 3", "lasexta", "la sexta", "neox", "nova", "mega", "atreseries",
    "telecinco", "cuatro", "fdf", "energy", "divinity", "boing", "be mad",
    "dmax", "dkiss", "paramount", "gol play", "ten", "real madrid tv"
]

OPEN_INT_KEYWORDS = [
    "sat", "int", "internacional", "europa", "global", "exterior",
    "cat", "net", "24h", "24 horas", "youtube", "parlamento", "negocios"
]


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text.lower()).strip()


def slugify(text: str) -> str:
    s = normalize(text)
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s or "channel"


def is_likely_geo_blocked(name: str, explicit_geo: bool = False) -> bool:
    n = normalize(name)
    if any(k in n for k in OPEN_INT_KEYWORDS):
        return False
    if explicit_geo:
        return True
    for kw in KNOWN_GEO_ES_KEYWORDS:
        if n == kw or n.startswith(kw + " "):
            return True
    return False


def resolve_youtube_live(
    channel_id: Optional[str],
    handle: Optional[str] = None,
    exclude_keywords: Optional[List[str]] = None
) -> Dict[str, Any]:
    """Résout le direct YouTube 24/7 actif sans clé API, en filtrant les flux radio."""
    exclude = [normalize(k) for k in (exclude_keywords or [])]
    embed_permanent = (
        f"https://www.youtube.com/embed/live_stream?channel={channel_id}&autoplay=1&playsinline=1"
        if channel_id else None
    )
    fallback_watch = (
        f"https://www.youtube.com/channel/{channel_id}/live"
        if channel_id else (f"https://www.youtube.com/{handle}/live" if handle else None)
    )
    result: Dict[str, Any] = {
        "channel_id": channel_id,
        "video_id": None,
        "watch_url": fallback_watch,
        "embed_url": embed_permanent,
        "is_live": False,
    }

    # 1. Inspecter la page /streams pour sélectionner le bon flux TV (ex: exclure Radio Galega sur @TVG)
    streams_urls = []
    if handle:
        streams_urls.append(f"https://www.youtube.com/{handle}/streams")
    if channel_id:
        streams_urls.append(f"https://www.youtube.com/channel/{channel_id}/streams")

    for url in streams_urls:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=12)
            if resp.status_code != 200:
                continue
            html = resp.text
            # Détecter l'ID de chaîne réel si absent
            if not result["channel_id"]:
                cid_m = re.search(r'"externalId":"(UC[a-zA-Z0-9_-]{22})"', html)
                if cid_m:
                    result["channel_id"] = cid_m.group(1)
                    result["embed_url"] = f"https://www.youtube.com/embed/live_stream?channel={result['channel_id']}&autoplay=1&playsinline=1"

            # Chercher les vidéos actuellement en direct (BADGE_STYLE_TYPE_LIVE_NOW ou style":"LIVE")
            candidates = re.findall(
                r'"videoId":"([a-zA-Z0-9_-]{11})".{0,1200}?"title":\{"runs":\[\{"text":"([^"]{1,180})".{0,1500}?"LIVE"',
                html
            )
            for vid, title in candidates:
                nt = normalize(title)
                if any(ex in nt for ex in exclude):
                    continue
                result["video_id"] = vid
                result["watch_url"] = f"https://www.youtube.com/watch?v={vid}"
                result["embed_url"] = f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1"
                result["is_live"] = True
                return result
        except Exception as e:
            print(f"[YT] Erreur /streams {url}: {e}")

    # 2. Secours via /live direct
    live_urls = []
    if channel_id:
        live_urls.append(f"https://www.youtube.com/channel/{channel_id}/live")
    if handle:
        live_urls.append(f"https://www.youtube.com/{handle}/live")

    for url in live_urls:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            if resp.status_code == 200:
                html = resp.text
                is_live = '"isLive":true' in html or '"isLiveNow":true' in html
                m = re.search(r'"canonicalUrl":"https://www\.youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})"', html)
                if not m:
                    m = re.search(r'<link rel="canonical" href="https://www\.youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})"', html)
                if m and is_live:
                    vid = m.group(1)
                    result["video_id"] = vid
                    result["watch_url"] = f"https://www.youtube.com/watch?v={vid}"
                    result["embed_url"] = f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1"
                    result["is_live"] = True
                    return result
        except Exception as e:
            print(f"[YT] Erreur /live {url}: {e}")

    return result


def check_hls_alive(url: str) -> bool:
    if not url or not url.startswith("http"):
        return False
    try:
        r = requests.get(url, headers=HEADERS, timeout=7, stream=True, allow_redirects=True)
        ok = r.status_code in (200, 206)
        r.close()
        return ok
    except Exception:
        return False


def parse_m3u(content: str, source_name: str) -> List[Dict[str, Any]]:
    channels = []
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    current_meta: Optional[Dict[str, Any]] = None

    for line in lines:
        if line.startswith("#EXTINF:"):
            tvg_id = re.search(r'tvg-id="([^"]*)"', line)
            tvg_logo = re.search(r'tvg-logo="([^"]*)"', line)
            group = re.search(r'group-title="([^"]*)"', line)
            name = line.split(",")[-1].strip()
            # Nettoyer les tags type (720p) [Geo-blocked]
            clean_name = re.sub(r"\s*\([^)]*p\)", "", name).strip()
            geo_hint = "geo-blocked" in name.lower()
            clean_name = re.sub(r"\s*\[[^\]]*\]", "", clean_name).strip()
            current_meta = {
                "name": clean_name or name,
                "epg_id": tvg_id.group(1) if tvg_id else "",
                "logo": tvg_logo.group(1) if tvg_logo else "",
                "region": group.group(1) if group else "España",
                "web": "",
                "geo_hint": geo_hint,
                "source": source_name,
            }
        elif not line.startswith("#") and current_meta:
            url = line
            fmt = "youtube" if ("youtube.com" in url or "youtu.be" in url) else ("dash" if ".mpd" in url else "hls")
            current_meta["streams"] = [{"url": url, "format": fmt, "source": source_name}]
            current_meta["geo_es"] = is_likely_geo_blocked(current_meta["name"], current_meta.pop("geo_hint", False))
            channels.append(current_meta)
            current_meta = None
    return channels


def fetch_tdt_channels() -> List[Dict[str, Any]]:
    channels: List[Dict[str, Any]] = []
    try:
        print("[TDT] Téléchargement tv.json...")
        r = requests.get(TDT_JSON_URL, headers=HEADERS, timeout=20)
        r.raise_for_status()
        data = r.json()

        for country in data.get("countries", []):
            if normalize(country.get("name", "")) not in ("spain", "espana", "es"):
                continue
            for ambit in country.get("ambits", []):
                ambit_name = ambit.get("name", "España")
                for ch in ambit.get("channels", []):
                    name = (ch.get("name") or "").strip()
                    if not name:
                        continue
                    streams = []
                    geo_flag = False
                    for opt in ch.get("options", []):
                        url = (opt.get("url") or "").strip()
                        if not url:
                            continue
                        fmt_raw = (opt.get("format") or "").lower()
                        if opt.get("geo2") or opt.get("geo"):
                            geo_flag = True
                        if "youtube" in url or "youtu.be" in url or fmt_raw == "youtube":
                            fmt = "youtube"
                        elif fmt_raw == "mpd" or ".mpd" in url:
                            fmt = "dash"
                        else:
                            fmt = "hls"
                        streams.append({"url": url, "format": fmt, "source": "TDTChannels"})

                    if streams or ch.get("web"):
                        channels.append({
                            "name": name,
                            "epg_id": ch.get("epg_id") or "",
                            "logo": ch.get("logo") or "",
                            "region": ambit_name,
                            "web": ch.get("web") or "",
                            "geo_es": is_likely_geo_blocked(name, geo_flag),
                            "streams": streams,
                            "source": "TDTChannels",
                        })
        print(f"[TDT] {len(channels)} chaînes espagnoles chargées depuis tv.json")
        if channels:
            return channels
    except Exception as e:
        print(f"[TDT] Erreur tv.json ({e}), secours tv.m3u8...")

    try:
        r = requests.get(TDT_M3U_URL, headers=HEADERS, timeout=20)
        r.raise_for_status()
        parsed = parse_m3u(r.text, "TDTChannels-M3U")
        print(f"[TDT] {len(parsed)} chaînes chargées depuis tv.m3u8")
        return parsed
    except Exception as e:
        print(f"[TDT] Erreur secours tv.m3u8: {e}")
        return []


def fetch_m3u_source(url: str, name: str) -> List[Dict[str, Any]]:
    try:
        print(f"[{name}] Téléchargement {url}...")
        r = requests.get(url, headers=HEADERS, timeout=20)
        r.raise_for_status()
        parsed = parse_m3u(r.text, name)
        print(f"[{name}] {len(parsed)} chaînes chargées")
        return parsed
    except Exception as e:
        print(f"[{name}] Erreur: {e}")
        return []


def map_category(region: str, geo_es: bool) -> str:
    r = normalize(region)
    if "general" in r or "nacional" in r or "estatal" in r:
        return "🇪🇸 Nationales (IP ES)" if geo_es else "🇪🇸 Nationales (Direct France)"
    if any(k in r for k in ["informativ", "news", "noticias"]):
        return "📰 Infos & Actualités"
    if any(k in r for k in ["deport", "sport"]):
        return "⚽ Sports"
    if any(k in r for k in ["infantil", "kids"]):
        return "🧸 Jeunesse"
    if any(k in r for k in ["music", "radio"]):
        return "🎵 Musique & Culture"
    if r in ("", "undefined", "spain", "espana"):
        return "🇪🇸 Nationales (IP ES)" if geo_es else "📺 Autres chaînes ES"
    return f"📍 {region}"


def dedupe_streams(streams: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen = set()
    out = []
    for s in streams:
        u = (s.get("url") or "").strip()
        if u and u not in seen:
            seen.add(u)
            out.append(s)
    return out


def build() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    priorities = json.loads(PRIORITY_FILE.read_text(encoding="utf-8"))

    tdt_list = fetch_tdt_channels()
    free_tv_list = fetch_m3u_source(FREE_TV_ES_URL, "Free-TV")
    iptv_list = fetch_m3u_source(IPTV_ORG_ES_URL, "IPTV-org")
    all_raw = tdt_list + free_tv_list + iptv_list

    merged_map: Dict[str, Dict[str, Any]] = {}
    for ch in all_raw:
        key = normalize(ch["name"])
        if not key:
            continue
        if key not in merged_map:
            merged_map[key] = {
                "id": slugify(ch["name"]),
                "rank": 999,
                "name": ch["name"],
                "category": map_category(ch.get("region", ""), ch.get("geo_es", False)),
                "region": ch.get("region", "España"),
                "epg_id": ch.get("epg_id", ""),
                "logo": ch.get("logo", ""),
                "web_player": ch.get("web", ""),
                "works_in_france": not ch.get("geo_es", False),
                "geo_es": ch.get("geo_es", False),
                "streams": list(ch.get("streams", [])),
                "youtube": None,
                "is_priority": False,
            }
        else:
            existing = merged_map[key]
            existing["streams"].extend(ch.get("streams", []))
            if not existing["logo"] and ch.get("logo"):
                existing["logo"] = ch["logo"]
            if not existing["epg_id"] and ch.get("epg_id"):
                existing["epg_id"] = ch["epg_id"]
            if not existing["web_player"] and ch.get("web"):
                existing["web_player"] = ch["web"]

    final_channels: List[Dict[str, Any]] = []
    consumed_keys = set()

    for p in priorities:
        collected_streams: List[Dict[str, Any]] = []
        found_logo = p.get("logo", "")
        found_epg = p.get("epg_id", "")

        for kw in p.get("match_keywords", []):
            nkw = normalize(kw)
            for key, item in merged_map.items():
                if nkw == key or (len(nkw) >= 5 and nkw in key):
                    collected_streams.extend(item["streams"])
                    if not found_epg and item["epg_id"]:
                        found_epg = item["epg_id"]
                    if not found_logo and item["logo"]:
                        found_logo = item["logo"]
                    if nkw == key:
                        consumed_keys.add(key)

        for fb in p.get("fallback_hls", []):
            collected_streams.append({"url": fb, "format": "hls", "source": "BurraTV-Fallback"})

        yt_info = None
        if p.get("youtube_channel_id") or p.get("youtube_handle"):
            yt_info = resolve_youtube_live(
                p.get("youtube_channel_id"),
                p.get("youtube_handle"),
                p.get("youtube_exclude_keywords")
            )
            if yt_info and yt_info.get("watch_url"):
                collected_streams.append({
                    "url": yt_info["watch_url"],
                    "format": "youtube",
                    "source": "YouTube-Official",
                    "verified": bool(yt_info.get("is_live")),
                })

        streams_clean = dedupe_streams(collected_streams)
        hls_streams = [s for s in streams_clean if s["format"] in ("hls", "dash")]
        other_streams = [s for s in streams_clean if s["format"] not in ("hls", "dash")]

        verified_hls, dead_hls = [], []
        if hls_streams:
            with ThreadPoolExecutor(max_workers=6) as pool:
                futures = {pool.submit(check_hls_alive, s["url"]): s for s in hls_streams}
                for fut in as_completed(futures):
                    s = futures[fut]
                    if fut.result():
                        s["verified"] = True
                        verified_hls.append(s)
                    else:
                        s["verified"] = False
                        dead_hls.append(s)

        ordered_streams = verified_hls + other_streams + dead_hls

        final_channels.append({
            "id": p["id"],
            "rank": p["rank"],
            "name": p["name"],
            "category": p["category"],
            "region": p["region"],
            "epg_id": found_epg,
            "logo": found_logo,
            "web_player": p.get("web_player", ""),
            "works_in_france": p.get("works_in_france", True),
            "geo_es": not p.get("works_in_france", True),
            "streams": ordered_streams,
            "youtube": yt_info,
            "is_priority": True,
        })

    for key, item in merged_map.items():
        if key in consumed_keys:
            continue
        item["streams"] = dedupe_streams(item["streams"])
        if not item["streams"] and not item["web_player"]:
            continue
        final_channels.append(item)

    final_channels.sort(
        key=lambda c: (
            0 if c["is_priority"] else 1,
            c["rank"],
            0 if c["works_in_france"] else 1,
            normalize(c["name"]),
        )
    )

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    france_count = sum(1 for c in final_channels if c["works_in_france"])

    catalog = {
        "app": "BurraTV",
        "version": "1.0.0",
        "updated_at": now_iso,
        "epg_url": EPG_URL,
        "stats": {
            "total_channels": len(final_channels),
            "works_in_france": france_count,
            "geo_es": len(final_channels) - france_count,
        },
        "channels": final_channels,
    }

    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2)
    (DATA_DIR / "burratv_catalog.json").write_text(catalog_text, encoding="utf-8")

    # Synchroniser aussi un fallback léger (top 40 chaînes) dans les assets Android si le dossier existe
    if (ROOT / "android" / "app" / "src" / "main").exists():
        ANDROID_FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        fallback_catalog = dict(catalog)
        fallback_catalog["channels"] = final_channels[:40]
        ANDROID_FALLBACK.write_text(json.dumps(fallback_catalog, ensure_ascii=False, indent=2), encoding="utf-8")

    # Générer la playlist M3U universelle (TiviMate, Kodi, Televizo, VLC)
    m3u_lines = [f'#EXTM3U x-tvg-url="{EPG_URL}"']
    for ch in final_channels:
        hls_best = next((s["url"] for s in ch["streams"] if s["format"] in ("hls", "dash")), None)
        if not hls_best:
            continue
        badge = "" if ch["works_in_france"] else " [IP ES]"
        group = ch["category"].replace('"', "")
        name_clean = (ch["name"] + badge).replace(",", " ")
        m3u_lines.append(
            f'#EXTINF:-1 tvg-id="{ch["epg_id"]}" tvg-name="{name_clean}" '
            f'tvg-logo="{ch["logo"]}" group-title="{group}",{name_clean}'
        )
        m3u_lines.append(hls_best)

    (DOCS_DIR / "burratv.m3u").write_text("\n".join(m3u_lines) + "\n", encoding="utf-8")
    print(f"[OK] BurraTV généré : {len(final_channels)} chaînes ({france_count} Direct France)")


if __name__ == "__main__":
    build()
