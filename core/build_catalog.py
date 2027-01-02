#!/usr/bin/env python3
"""
BurraTV v3.0 Multi-Country & European Football Catalog Builder
Agrège et vérifie :
  - 🇪🇸 Espagne : TDTChannels + Free-TV ES + IPTV-org ES
  - 🇵🇹 Portugal : LITUATUI/M3UPT + Free-TV PT + IPTV-org PT
  - 🇫🇷 France : Free-TV FR + IPTV-org FR
  - ⚽ Foot Européen : UCL, Europa League, Conference, Liga Portugal, Premier League/FA Cup, LaLiga, Serie A, Bundesliga
  - 🏒 NHL : DAZN gratuit, TVA Sports, RDS, NHL Officiel, ran NHL
  - 🛡️ Tags Auto-VPN par pays (ES, PT, CH, BE, UK, DE, IE, IT) pour FastestVPN intégré
  - 📅 EPG multi-pays auto-actualisé (ES, PT, FR)
"""

import base64
import json
import re
from urllib.parse import unquote
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET
import requests

ROOT = Path(__file__).resolve().parent.parent
PRIORITY_FILE = ROOT / "core" / "priority_channels.json"
REPLAYS_FILE = ROOT / "core" / "replays.json"
DOCS_DIR = ROOT / "docs"
DATA_DIR = DOCS_DIR / "data"
ANDROID_FALLBACK = ROOT / "android" / "app" / "src" / "main" / "assets" / "burratv_fallback.json"

TDT_JSON_URL = "https://www.tdtchannels.com/lists/tv.json"
TDT_M3U_URL = "https://www.tdtchannels.com/lists/tv.m3u8"
FREE_TV_ES_URL = "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_spain.m3u8"
IPTV_ORG_ES_URL = "https://iptv-org.github.io/iptv/countries/es.m3u"

M3UPT_URL = "https://raw.githubusercontent.com/LITUATUI/M3UPT/main/M3U/M3UPT.m3u"
FREE_TV_PT_URL = "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_portugal.m3u8"
IPTV_ORG_PT_URL = "https://iptv-org.github.io/iptv/countries/pt.m3u"

FREE_TV_FR_URL = "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_france.m3u8"
IPTV_ORG_FR_URL = "https://iptv-org.github.io/iptv/countries/fr.m3u"
SCHUMIJO_FR_URL = "https://raw.githubusercontent.com/schumijo/iptv/main/fr.m3u8"

IPTV_ORG_SPORTS_URL = "https://iptv-org.github.io/iptv/categories/sports.m3u"
EXTRA_DAILY_PRIORITY_M3US = [
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_uk.m3u8", "SPORT", "Free-TV-UK"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_germany.m3u8", "SPORT", "Free-TV-DE"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_italy.m3u8", "SPORT", "Free-TV-IT"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_switzerland.m3u8", "SPORT", "Free-TV-CH"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_austria.m3u8", "SPORT", "Free-TV-AT"),
    ("https://iptv-org.github.io/iptv/countries/at.m3u", "SPORT", "IPTV-org-AT"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_belgium.m3u8", "SPORT", "Free-TV-BE"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_canada.m3u8", "SPORT", "Free-TV-CA"),
    ("https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_usa.m3u8", "SPORT", "Free-TV-US"),
    ("https://iptv-org.github.io/iptv/countries/uk.m3u", "SPORT", "IPTV-org-UK"),
    ("https://iptv-org.github.io/iptv/countries/de.m3u", "SPORT", "IPTV-org-DE"),
    ("https://iptv-org.github.io/iptv/countries/it.m3u", "SPORT", "IPTV-org-IT"),
    ("https://iptv-org.github.io/iptv/countries/ch.m3u", "SPORT", "IPTV-org-CH"),
    ("https://iptv-org.github.io/iptv/countries/be.m3u", "SPORT", "IPTV-org-BE"),
    ("https://iptv-org.github.io/iptv/countries/us.m3u", "SPORT", "IPTV-org-US"),
    ("https://iptv-org.github.io/iptv/countries/ca.m3u", "SPORT", "IPTV-org-CA"),
]

def is_russian_or_cyrillic(name: str, url: str = "") -> bool:
    """Sépare strictement les chaînes/flux russes ou cyrilliques (Match!, Sport TV RU...) des chaînes Sport PT/FR."""
    if any("\u0400" <= ch <= "\u04FF" for ch in (name or "")):
        return True
    low = f"{name or ''} {url or ''}".lower()
    ru_markers = (".ru/", ".ru:", "matchtv", "match!", "ntv+", "ntv plus", "khl ", "russia", "russian", " (ru)", "[ru]", "sport ru", "boets", "okko", "rutube", "vkvideo")
    return any(m in low for m in ru_markers)

def canonical_channel_group_key(name: str) -> str:
    """Regroupe les doublons portant le même nom (ex: 'TF1 HD', 'TF1 (1080p)', 'TF1 FR' -> 'tf1')."""
    n = normalize(name)
    n = re.sub(r"[\[\]\(\)\{\}\|·•\-_:/]+", " ", n)
    n = re.sub(r"\b(hd|fhd|uhd|4k|sd|1080p|720p|540p|geo|blocked|not|24|7|backup|alt|direct|live|officiel)\b", " ", n)
    n = re.sub(r"\s+", " ", n).strip()
    return n

def clean_display_name(name: str) -> str:
    """Supprime les parenthèses (...) et crochets [...] pour garder un nom de chaîne court et moderne."""
    if not name:
        return ""
    s = re.sub(r"\s*\([^)]*\)", "", name)
    s = re.sub(r"\s*\[[^\]]*\]", "", s)
    s = re.sub(r"\s*[—–\-·|/:]+\s*$", "", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return s or name.strip()

ESPN_MATCH_FEEDS = [
    ("LDC", "UEFA Champions League", "soccer/uefa.champions", ["foot_rts2_ch", "foot_rtl_club_be", "foot_zdf_rtl_de", "foot_rte2_ie", "tvi_pt", "foot_canal_foot", "foot_canal_yt", "sport_sporttv_pt", "m6_fr"]),
    ("EUROPA", "UEFA Europa League", "soccer/uefa.europa", ["foot_rtbf_tipik_be", "foot_rts2_ch", "foot_sic_uel_pt", "foot_tv8_it", "m6_fr", "foot_canal_foot", "foot_canal_yt", "sport_sporttv_pt"]),
    ("CONF", "UEFA Conference League", "soccer/uefa.europa.conf", ["foot_rtbf_tipik_be", "foot_rts2_ch", "foot_canal_foot", "foot_canal_yt", "sport_sporttv_pt"]),
    ("LIGUE1", "Ligue 1", "soccer/fra.1", ["foot_canal_foot", "sport_beinsports_fr", "foot_lequipe"]),
    ("LALIGA", "LaLiga", "soccer/esp.1", ["sport_beinsports_fr", "sport_beinsports_2_fr", "foot_gol_play_es", "foot_rmtv_es", "la1_rtve_es"]),
    ("PL", "Premier League", "soccer/eng.1", ["foot_canal_foot", "foot_canal_yt", "sport_sporttv_pt", "foot_bbc_one_uk"]),
    ("SERIEA", "Serie A", "soccer/ita.1", ["foot_tv8_it", "foot_lequipe", "sport_sporttv_2_pt"]),
    ("BUNDES", "Bundesliga", "soccer/ger.1", ["sport_beinsports_fr", "sport_beinsports_2_fr", "foot_zdf_rtl_de"]),
    ("LIGAPT", "Liga Portugal", "soccer/por.1", ["sport_sporttv_pt", "sport_sporttv_2_pt", "sport_sporttv_3_pt", "sport_sporttv_plus_pt", "foot_canal11_pt", "rtp_1", "rtp_internacional"]),
    ("NHL", "NHL Hockey", "hockey/nhl", ["nhl_network", "nhl_dazn_free", "sport_beinsports_fr", "sport_beinsports_2_fr", "nhl_ran_de", "nhl_tva_sports_fr", "nhl_rds_fr", "nhl_sport_en_france"]),
]

def fetch_upcoming_sports_matches(channels_index: Dict[str, Dict[str, Any]], days_ahead: int = 14) -> List[Dict[str, Any]]:
    """Récupère les prochains matchs (LDC, Europa, Conference, Foot EU, Liga PT, NHL) via ESPN (14j + prochaine journée) + secours TheSportsDB."""
    from datetime import datetime, timedelta, timezone
    now_utc = datetime.now(timezone.utc)
    start_str = now_utc.strftime("%Y%m%d")
    end_str = (now_utc + timedelta(days=days_ahead)).strftime("%Y%m%d")

    TSDB_IDS = {
        "UEFA Champions League": "4480",
        "UEFA Europa League": "4481",
        "UEFA Conference League": "5071",
        "Ligue 1": "4334",
        "Premier League": "4328",
        "LaLiga": "4335",
        "Serie A": "4332",
        "Bundesliga": "4331",
        "Liga Portugal": "4344",
        "NHL Hockey": "4380",
    }

    def _rank_channels(default_ch_ids: List[str]) -> List[str]:
        ch_candidates = []
        for cid in default_ch_ids:
            ch_obj = channels_index.get(cid)
            if not ch_obj:
                continue
            has_verified = any(s.get("verified") and s.get("format") in ("hls", "dash") for s in ch_obj.get("streams", []))
            has_hls = any(s.get("format") in ("hls", "dash") for s in ch_obj.get("streams", []))
            no_vpn = bool(ch_obj.get("works_in_france", True))
            ch_candidates.append((0 if (has_verified and no_vpn) else (1 if has_hls else 2), cid))
        ch_candidates.sort(key=lambda x: x[0])
        return [cid for _, cid in ch_candidates[:4]] or default_ch_ids[:3]

    def _parse_espn(data: Dict[str, Any], group_code: str, comp_name: str, mapped_ids: List[str]) -> List[Dict[str, Any]]:
        out = []
        for ev in data.get("events", []):
            ev_id = str(ev.get("id") or "")
            date_iso = ev.get("date") or ""
            comp = (ev.get("competitions") or [{}])[0]
            competitors = comp.get("competitors") or []
            home = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0] if competitors else {})
            away = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1] if len(competitors) > 1 else {})
            home_name = (home.get("team") or {}).get("shortDisplayName") or (home.get("team") or {}).get("displayName") or ""
            away_name = (away.get("team") or {}).get("shortDisplayName") or (away.get("team") or {}).get("displayName") or ""
            if not home_name or not away_name:
                continue
            status_obj = comp.get("status") or ev.get("status") or {}
            st_state = (status_obj.get("type") or {}).get("state") or "pre"
            if st_state == "post":
                continue
            is_live = st_state == "in"
            score_txt = ""
            if is_live:
                hs = home.get("score") or "0"
                as_ = away.get("score") or "0"
                clk = status_obj.get("displayClock") or ""
                score_txt = f"{hs}-{as_}" + (f" ({clk})" if clk else "")
            tv_names = []
            for br in (comp.get("broadcasts") or []):
                for nm in (br.get("names") or []):
                    if nm and nm not in tv_names:
                        tv_names.append(nm)
            short_det = ((status_obj.get("type") or {}).get("shortDetail") or "").strip()
            live_clk = short_det if (is_live and short_det and "scheduled" not in short_det.lower()) else (status_obj.get("displayClock") or "" if is_live else "")
            out.append({
                "id": f"{group_code.lower()}_{ev_id}",
                "group": group_code,
                "competition": comp_name,
                "home": home_name,
                "away": away_name,
                "home_logo": (home.get("team") or {}).get("logo") or "",
                "away_logo": (away.get("team") or {}).get("logo") or "",
                "home_score": str(home.get("score") or "0") if is_live else "",
                "away_score": str(away.get("score") or "0") if is_live else "",
                "live_clock": live_clk,
                "kickoff_iso": date_iso,
                "is_live": is_live,
                "score": score_txt,
                "broadcasters": filter_fr_eu_broadcasters(tv_names, group_code),
                "channel_ids": mapped_ids,
            })
        return out

    def _fetch_one(feed):
        group_code, comp_name, path, default_ch_ids = feed
        mapped_ids = _rank_channels(default_ch_ids)
        hdrs = {"User-Agent": "Mozilla/5.0 (compatible; BurraTV/14.2)"}
        # 1. ESPN 14 jours puis ESPN journée par défaut (couvre trêves LDC/Europa)
        for url in [
            f"https://site.api.espn.com/apis/site/v2/sports/{path}/scoreboard?dates={start_str}-{end_str}&limit=40",
            f"https://site.api.espn.com/apis/site/v2/sports/{path}/scoreboard",
        ]:
            try:
                r = requests.get(url, headers=hdrs, timeout=9)
                if r.status_code == 200:
                    found = _parse_espn(r.json(), group_code, comp_name, mapped_ids)
                    if found:
                        return found
            except Exception:
                pass
        # 2. Secours TheSportsDB (renvoie toujours les 15 prochains matchs planifiés !)
        lid = TSDB_IDS.get(comp_name)
        if lid:
            try:
                r2 = requests.get(f"https://www.thesportsdb.com/api/v1/json/3/eventsnextleague.php?id={lid}", headers=hdrs, timeout=9)
                if r2.status_code == 200:
                    evs = r2.json().get("events") or []
                    out2 = []
                    for ev in evs[:15]:
                        hn = ev.get("strHomeTeam") or ""
                        an = ev.get("strAwayTeam") or ""
                        if not hn or not an:
                            continue
                        ts = ev.get("strTimestamp") or (f"{ev.get('dateEvent','')}T{(ev.get('strTime') or '20:00:00')[:8]}Z" if ev.get("dateEvent") else "")
                        out2.append({
                            "id": f"tsdb_{ev.get('idEvent','')}",
                            "group": group_code,
                            "competition": comp_name,
                            "home": hn,
                            "away": an,
                            "kickoff_iso": ts,
                            "is_live": False,
                            "score": "",
                            "broadcasters": filter_fr_eu_broadcasters([], group_code),
                            "channel_ids": mapped_ids,
                        })
                    if out2:
                        return out2
            except Exception:
                pass
        return []

    results: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(_fetch_one, feed) for feed in ESPN_MATCH_FEEDS]
        for fut in as_completed(futs):
            try:
                results.extend(fut.result())
            except Exception:
                pass

    # Dédupliquer & trier (EN DIRECT d'abord puis chronologique)
    seen = set()
    uniq = []
    for m in results:
        if m["id"] not in seen:
            seen.add(m["id"])
            uniq.append(m)
    uniq.sort(key=lambda m: (0 if m.get("is_live") else 1, m.get("kickoff_iso") or "9999"))
    fr_bcast_map = scrape_fr_sports_tv_broadcasters()
    if fr_bcast_map:
        for m in uniq:
            hn = normalize(m.get("home") or "")
            an = normalize(m.get("away") or "")
            for pair_k, b_list in fr_bcast_map.items():
                p1, p2 = pair_k.split("|", 1)
                if ((len(hn) >= 4 and (hn in p1 or p1 in hn)) and (len(an) >= 4 and (an in p2 or p2 in an))) or (
                    (len(hn) >= 4 and (hn in p2 or p2 in hn)) and (len(an) >= 4 and (an in p1 or p1 in an))
                ):
                    m["broadcasters"] = list(dict.fromkeys(b_list + (m.get("broadcasters") or [])))[:5]
                    break
    print(f"[MATCHS-14J] {len(uniq)} matchs a venir (ESPN + TheSportsDB + TV FR) recuperes !")
    return uniq[:180]


US_ONLY_BROADCASTER_TOKENS = (
    "usa net", "usa network", "peacock", "espn+", "espn plus", "espn deportes",
    "paramount+", "paramount plus", "fubo", "telemundo", "universo", "tudn",
    "vix", "fs1", "fs2", "fox sports", "nbc", "cbs", "abc", "tnt", "trutv",
    "tru tv", "tele", "sirius", "max", "golazo", "nesn", "msg", "bally",
    "sportsnet", "tsn", "nhl network"
)

FR_DEFAULT_BROADCASTERS_BY_GROUP = {
    "LDC": ["Canal+ Foot", "Canal+ Sport", "RTS 2", "RTL Club"],
    "EUROPA": ["Canal+ Foot", "Canal+ Sport", "M6", "RTS 2"],
    "CONF": ["Canal+ Foot", "Canal+ Sport", "RTS 2"],
    "LIGUE1": ["DAZN", "beIN SPORTS 1", "Canal+ Foot"],
    "LALIGA": ["beIN SPORTS 1", "beIN SPORTS 2"],
    "PL": ["Canal+ Foot", "Canal+ Sport"],
    "SERIEA": ["L'Équipe", "DAZN"],
    "BUNDES": ["beIN SPORTS 1", "beIN SPORTS 2"],
    "LIGAPT": ["beIN SPORTS 1", "Sport TV 1", "Sport TV 2"],
    "NHL": ["beIN SPORTS 1", "beIN SPORTS 2", "DAZN"],
}


def filter_fr_eu_broadcasters(raw_names: List[str], group_code: str) -> List[str]:
    clean: List[str] = []
    for nm in (raw_names or []):
        low = normalize(nm)
        if not low or len(low) < 3:
            continue
        if any(bad == low or bad in low for bad in US_ONLY_BROADCASTER_TOKENS):
            continue
        if nm not in clean:
            clean.append(nm)
    if not clean:
        clean = list(FR_DEFAULT_BROADCASTERS_BY_GROUP.get(group_code, []))
    return clean[:5]


def scrape_fr_sports_tv_broadcasters() -> Dict[str, List[str]]:
    """Récupère quotidiennement les vrais diffuseurs TV FR (Canal+ Foot, beIN, DAZN, RMC, M6, TF1, RTS 2, RTL Club)."""
    mapping: Dict[str, List[str]] = {}
    known_fr = [
        ("canal+ foot", "Canal+ Foot"),
        ("canal plus foot", "Canal+ Foot"),
        ("canal+ sport", "Canal+ Sport"),
        ("canal+", "Canal+"),
        ("bein sports 1", "beIN SPORTS 1"),
        ("bein sports 2", "beIN SPORTS 2"),
        ("bein sports 3", "beIN SPORTS 3"),
        ("bein sports", "beIN SPORTS"),
        ("dazn 1", "DAZN 1"),
        ("dazn", "DAZN"),
        ("rmc sport 1", "RMC Sport 1"),
        ("rmc sport 2", "RMC Sport 2"),
        ("rmc sport", "RMC Sport"),
        ("eurosport 1", "Eurosport 1"),
        ("eurosport 2", "Eurosport 2"),
        ("m6", "M6"),
        ("tf1", "TF1"),
        ("rts 2", "RTS 2"),
        ("rtl club", "RTL Club"),
        ("l'equipe", "L'Équipe"),
    ]
    sources = [
        "https://www.footao.tv/",
        "https://www.programme-tv.net/programme/sport.html",
    ]
    for url in sources:
        try:
            r = requests.get(url, headers=HEADERS, timeout=9)
            if r.status_code != 200:
                continue
            html = re.sub(r"<[^>]+>", " ", r.text)
            html = re.sub(r"\s+", " ", html)
            for m in re.finditer(r"([A-ZÀ-Ü][A-Za-zÀ-ÿ0-9'. ]{2,28})\s*(?:-|vs|–|/)\s*([A-ZÀ-Ü][A-Za-zÀ-ÿ0-9'. ]{2,28})(.{0,160})", html):
                t1 = normalize(m.group(1))
                t2 = normalize(m.group(2))
                tail = normalize(m.group(3))
                if len(t1) < 3 or len(t2) < 3:
                    continue
                found_b = [lbl for (kw, lbl) in known_fr if kw in tail]
                if found_b:
                    key = f"{t1}|{t2}"
                    prev = mapping.get(key, [])
                    for b in found_b:
                        if b not in prev:
                            prev.append(b)
                    mapping[key] = prev[:4]
        except Exception:
            continue
    return mapping


WEB_HARVEST_EXCLUDE_TOKENS = (
    ".ru/", "russia", "rutube", "vk.com", "ok.ru", "arabic", "bein_ar",
    "/ar/", "mbc", "rotana", "al-jazeera", "turk", ".tr/", "trt", "atv.com.tr",
    "sample-aes", "widevine", "aranova.es", "secure2.footprint.net"
)

WEB_HARVEST_TARGETS: Dict[str, Tuple[List[str], List[str]]] = {
    # --- SPORTS PREMIUM (FR, PT, ES, EU) ---
    "foot_canal_foot": (["canal+ foot", "canal plus foot", "canal+foot", "c+ foot", "canal foot"], ["radio", "cinema", "kids", "series", "pluto"]),
    "foot_canal_yt": (["canal+ sport", "canal plus sport", "c+ sport", "canal+ live"], ["360", "radio", "cinema", "kids", "pluto", "africa"]),
    "sport_beinsports_fr": (["bein sports 1", "bein sport 1", "beinsports 1", "beinsport 1"], ["ar", "arabic", "tr", "turk", "usa", "en", "max", "xtra"]),
    "sport_beinsports_2_fr": (["bein sports 2", "bein sport 2", "beinsports 2", "beinsport 2"], ["ar", "arabic", "tr", "turk", "usa", "en", "max"]),
    "sport_beinsports_3_fr": (["bein sports 3", "bein sport 3", "beinsports 3", "beinsport 3"], ["ar", "arabic", "tr", "turk", "usa", "en", "max"]),
    "sport_rmcsport_fr": (["rmc sport 1", "rmc sports 1", "rmcsport 1", "rmc sport live 1"], ["radio", "story", "decouverte", "bfm"]),
    "sport_rmcsport_2_fr": (["rmc sport 2", "rmc sports 2", "rmcsport 2", "rmc sport live 2"], ["radio", "story", "decouverte"]),
    "sport_rmcsport_3_fr": (["rmc sport 3", "rmc sports 3", "rmcsport 3", "rmc sport live 3"], ["radio", "story", "decouverte"]),
    "sport_sporttv_pt": (["sport tv 1", "sporttv 1", "sport tv1", "sporttv1", "sptv1"], ["radio", "nba", "golf", "plus", "+"]),
    "sport_sporttv_2_pt": (["sport tv 2", "sporttv 2", "sport tv2", "sporttv2", "sptv2"], ["radio"]),
    "sport_sporttv_3_pt": (["sport tv 3", "sporttv 3", "sport tv3", "sporttv3", "sptv3"], ["radio"]),
    "sport_sporttv_4_pt": (["sport tv 4", "sporttv 4", "sport tv4", "sporttv4", "sptv4"], ["radio"]),
    "sport_sporttv_5_pt": (["sport tv 5", "sporttv 5", "sport tv5", "sporttv5", "sptv5"], ["radio"]),
    "sport_sporttv_6_pt": (["sport tv 6", "sporttv 6", "sport tv6", "sporttv6", "sptv6"], ["radio"]),
    "sport_sporttv_plus_pt": (["sport tv+", "sport tv +", "sporttv+", "sport tv plus"], ["radio"]),
    "nhl_dazn_free": (["dazn 1", "dazn1", "dazn france", "dazn ligue 1"], ["radio", "de", "it", "es", "jp"]),
    "sport_eurosport_fr": (["eurosport 1", "eurosport1", "eurosport france"], ["ru", "tr", "ar", "pl", "ro"]),
    "sport_eurosport_2_fr": (["eurosport 2", "eurosport2"], ["ru", "tr", "ar", "pl", "ro"]),
    "sport_teledeporte_es": (["teledeporte", "tdp", "rtve teledeporte"], ["radio"]),
    "foot_lequipe": (["l'equipe", "la chaine l'equipe", "lequipe tv"], ["radio"]),
    "foot_canal11_pt": (["canal 11", "canal11"], ["radio", "mexico", "once"]),
    "foot_rts2_ch": (["rts 2", "rts deux"], ["radio", "serbia", "srbija"]),
    "foot_rtl_club_be": (["rtl club", "club rtl"], ["radio"]),
    "foot_rtbf_tipik_be": (["tipik", "rtbf tipik"], ["radio"]),
    # --- FRANCE TNT ---
    "tf1_fr": (["tf1", "tf1 hd", "tf1 france", "tf1 suisse"], ["series", "films", "tfx", "radio", "info", "lci"]),
    "france_2": (["france 2", "france2", "fr2"], ["radio", "info", "24"]),
    "france_3": (["france 3", "france3", "fr3"], ["radio", "noa"]),
    "m6_fr": (["m6", "m6 hd", "m6 france", "m6 suisse"], ["music", "boutique", "radio", "kid"]),
    "w9_fr": (["w9", "w9 hd", "w9 france"], ["radio"]),
    "arte_fr": (["arte fr", "arte francais", "arte hd", "arte"], ["radio", "de", "deutsch", "concert"]),
    "bfmtv_fr": (["bfm tv", "bfmtv"], ["radio", "business", "paris", "lyon", "grand", "dici", "alsace", "normandie"]),
    "cnews_fr": (["cnews", "c news"], ["radio"]),
    "france24_fr": (["france 24 fr", "france 24 francais", "france 24"], ["en", "english", "es", "espanol", "ar", "arabic", "radio"]),
    # --- PORTUGAL ---
    "rtp_1": (["rtp 1", "rtp1"], ["radio", "madeira", "acores", "internacional", "africa", "memoria", "rtp 2", "rtp 3"]),
    "rtp_2": (["rtp 2", "rtp2"], ["radio", "rtp 1", "rtp 3"]),
    "rtp_3": (["rtp 3", "rtp3", "rtp noticias"], ["radio", "rtp 1", "rtp 2"]),
    "rtp_internacional": (["rtp internacional", "rtpi", "rtp int"], ["radio"]),
    "rtp_acores": (["rtp acores", "rtp açores"], ["radio"]),
    "rtp_madeira": (["rtp madeira"], ["radio"]),
    "sic_pt": (["sic", "sic hd", "sic portugal"], ["noticias", "mulher", "radical", "caras", "k", "internacional", "radio"]),
    "sic_noticias": (["sic noticias", "sic notícias"], ["radio"]),
    "tvi_pt": (["tvi", "tvi hd", "tvi portugal"], ["ficcao", "reality", "internacional", "africa", "24", "cnn", "radio"]),
    "cnn_portugal": (["cnn portugal", "cnn pt"], ["radio"]),
    "porto_canal": (["porto canal"], ["radio"]),
    # --- ESPAGNE ---
    "la1_rtve_es": (["la 1", "la1", "tve 1", "rtve la 1"], ["radio", "catalunya", "canarias", "la 2"]),
    "la2_rtve_es": (["la 2", "la2", "tve 2", "rtve la 2"], ["radio", "catalunya", "canarias"]),
    "tve_24h": (["24h", "canal 24 horas", "tve 24h"], ["radio"]),
    "antena3_es": (["antena 3", "antena3"], ["radio", "internacional", "mega", "neox", "nova"]),
    "lasexta_es": (["lasexta", "la sexta"], ["radio"]),
    "andalucia_tv": (["canal sur andalucia", "andalucia tv", "canal sur 1", "canal sur tv"], ["sur 2", "radio", "flamenco", "accesible", "mas"]),
    "extremadura_tv": (["canal extremadura", "extremadura tv"], ["sat", "satelite", "internacional", "radio"]),
    "tv_galicia": (["tvg europa", "galicia tv europa", "tv galicia europa"], ["radio", "tvg 2", "tvg2", "g2"]),
    "tv_galicia_es": (["tvg 1", "tvg1", "tvg hd", "tv galicia 1", "television de galicia"], ["europa", "america", "internacional", "tvg 2", "tvg2", "g2", "radio"]),
    "tvg_2_es": (["tvg 2", "tvg2", "g2", "tv galicia 2"], ["europa", "america", "radio"]),
    "aragon_tv_int": (["aragon tv", "aragontv", "aragon tv int"], ["radio", "deporte"]),
    "telemadrid_int": (["telemadrid int", "telemadrid internacional", "telemadrid"], ["laotra", "la otra", "onda madrid", "radio"]),
    "tv3_cat": (["tv3", "3cat", "tv3 cat"], ["radio", "324", "esport3", "sx3"]),
    "etb_basque": (["etb 1", "etb 2", "etb basque", "eitb"], ["radio"]),
    "foot_gol_play_es": (["gol play", "gol tv", "gol television"], ["radio", "peru", "colombia"]),
}


def scrape_streamtest_logs(pages: int = 4) -> List[Tuple[str, str]]:
    """Scrape les pages 1 à 4 de streamtest.in/logs pour récupérer des flux .m3u8 récemment testés."""
    pairs: List[Tuple[str, str]] = []
    seen = set()
    for page in range(1, pages + 1):
        url = "https://streamtest.in/logs" if page == 1 else f"https://streamtest.in/logs?page={page}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=8)
            if r.status_code != 200:
                continue
            html = r.text
            for m in re.finditer(r'(https?://[^\s"\'<>\\]+\.m3u8(?:\?[^\s"\'<>\\]*)?)', html, flags=re.IGNORECASE):
                u = m.group(1).rstrip(",;)]")
                low_u = u.lower()
                if u in seen or any(b in low_u for b in WEB_HARVEST_EXCLUDE_TOKENS):
                    continue
                seen.add(u)
                ctx_start = max(0, m.start() - 180)
                ctx_end = min(len(html), m.end() + 120)
                ctx = normalize(re.sub(r"<[^>]+>", " ", html[ctx_start:ctx_end]) + " " + u.replace("/", " ").replace("_", " ").replace("-", " "))
                pairs.append((ctx, u))
        except Exception:
            continue
    return pairs


def discover_github_public_m3u_urls(max_playlists: int = 12) -> List[str]:
    """Découvre automatiquement des playlists .m3u / .m3u8 publiques récemment mises à jour sur GitHub (FR, PT, ES, Sports)."""
    found: List[str] = []
    seen = set()
    queries = [
        "iptv france sports m3u8",
        "iptv france tnt tf1 m6 m3u",
        "iptv canal bein rmc dazn m3u",
        "iptv portugal sporttv rtp m3u",
        "iptv spain tdt teledeporte m3u8",
        "live tv french sport m3u8",
        "m3u8 bein sports rmc sport canal foot",
        "iptv eurosport sport tv portugal m3u8",
    ]
    gh_headers = {
        "User-Agent": "BurraTV-Harvester/16.5",
        "Accept": "application/vnd.github+json",
    }
    for q in queries:
        try:
            r = requests.get(
                "https://api.github.com/search/repositories",
                params={"q": q, "sort": "updated", "order": "desc", "per_page": 4},
                headers=gh_headers,
                timeout=8,
            )
            if r.status_code != 200:
                continue
            for repo in (r.json().get("items") or []):
                full_name = repo.get("full_name") or ""
                branch = repo.get("default_branch") or "main"
                if not full_name:
                    continue
                tr = requests.get(
                    f"https://api.github.com/repos/{full_name}/git/trees/{branch}?recursive=1",
                    headers=gh_headers,
                    timeout=7,
                )
                if tr.status_code != 200:
                    continue
                for node in (tr.json().get("tree") or []):
                    path = node.get("path") or ""
                    low_p = path.lower()
                    if not (low_p.endswith(".m3u") or low_p.endswith(".m3u8")):
                        continue
                    if any(x in low_p for x in ("adult", "xxx", "porn", "rus", "arab", "turk")):
                        continue
                    if any(k in low_p for k in ("fr", "pt", "es", "sport", "foot", "france", "portugal", "spain", "iptv", "playlist", "index")):
                        raw_u = f"https://raw.githubusercontent.com/{full_name}/{branch}/{path}"
                        if raw_u not in seen:
                            seen.add(raw_u)
                            found.append(raw_u)
                            if len(found) >= max_playlists:
                                return found
        except Exception:
            continue
    return found


def harvest_web_mirrors_for_channels(final_channels: List[Dict[str, Any]]) -> int:
    """
    Collecteur Web Automatique (toutes les 6h) :
    - Scrape streamtest.in/logs (pages 1..4) + playlists GitHub publiques fraîchement mises à jour.
    - Teste en parallèle (12 threads, check_hls_status == 'ALIVE'), exclut RU/AR/TR/HTML/DRM.
    - Fusionne en source 'Web-Auto' sans jamais écraser les flux officiels/existants (ni Défaut ★ / + Lien côté utilisateur).
    """
    raw_pairs: List[Tuple[str, str]] = []
    raw_pairs.extend(scrape_streamtest_logs(pages=8))

    gh_playlists = discover_github_public_m3u_urls(max_playlists=18)
    for pl_url in gh_playlists:
        try:
            r = requests.get(pl_url, headers=HEADERS, timeout=8)
            if r.status_code != 200 or "#EXTINF" not in r.text[:2000]:
                continue
            last_title = ""
            for line in r.text.splitlines():
                ln = line.strip()
                if not ln:
                    continue
                if ln.startswith("#EXTINF"):
                    last_title = normalize(ln.rsplit(",", 1)[-1] if "," in ln else ln)
                elif not ln.startswith("#") and last_title:
                    if ln.startswith(("http://", "https://")) and ".m3u8" in ln.lower():
                        raw_pairs.append((last_title, ln))
                    last_title = ""
        except Exception:
            continue

    by_id = {c["id"]: c for c in final_channels}
    candidates_by_ch: Dict[str, List[str]] = {}
    unique_urls_to_check: set = set()

    for title_ctx, u in raw_pairs:
        low_u = u.lower()
        if is_known_dead_url(u) or any(b in low_u for b in WEB_HARVEST_EXCLUDE_TOKENS):
            continue
        if any(b in title_ctx for b in ("russia", "arabic", "turk", "turkiye", "beinsport ar", "bein ar")):
            continue
        for cid, (inc_kws, exc_kws) in WEB_HARVEST_TARGETS.items():
            if cid not in by_id:
                continue
            if any(ex in title_ctx for ex in exc_kws):
                continue
            if any(kw in title_ctx for kw in inc_kws):
                existing_urls = {s.get("url") for s in (by_id[cid].get("streams") or [])}
                if u in existing_urls:
                    continue
                lst = candidates_by_ch.setdefault(cid, [])
                if u not in lst and len(lst) < 6:
                    lst.append(u)
                    unique_urls_to_check.add(u)

    if not unique_urls_to_check:
        print("[WEB-AUTO] 0 nouveau candidat Web-Auto à vérifier.")
        return 0

    print(f"[WEB-AUTO] Vérification parallèle (12 threads) de {len(unique_urls_to_check)} flux sur {len(candidates_by_ch)} chaînes cibles...")
    alive_urls: set = set()
    with ThreadPoolExecutor(max_workers=16) as pool:
        futs = {pool.submit(check_hls_status, u, 5): u for u in unique_urls_to_check}
        for fut in as_completed(futs):
            u = futs[fut]
            try:
                if fut.result() == "ALIVE":
                    alive_urls.add(u)
            except Exception:
                pass

    added_count = 0
    for cid, cand_list in candidates_by_ch.items():
        ch = by_id[cid]
        existing_urls = {s.get("url") for s in (ch.get("streams") or [])}
        new_streams = []
        for u in cand_list:
            if u in alive_urls and u not in existing_urls:
                new_streams.append({
                    "url": u,
                    "format": "hls",
                    "source": "Web-Auto",
                    "verified": True,
                })
                existing_urls.add(u)
                added_count += 1
        if new_streams:
            ch["streams"] = (ch.get("streams") or []) + new_streams
            ch["works_in_france"] = True

    print(f"[WEB-AUTO] {added_count} flux ALIVE fusionnés (source Web-Auto) !")
    return added_count

EPG_URLS = {
    "ES": "https://www.tdtchannels.com/epg/TV.xml.gz",
    "PT": "https://raw.githubusercontent.com/LITUATUI/M3UPT/main/EPG/epg-meo-pt.xml.gz",
    "FR": "https://epg.lat/files/fr.xml.gz",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "*/*",
}

KNOWN_GEO_ES = {
    "la 1", "la 2", "antena 3", "cuatro", "telecinco", "lasexta", "la sexta",
    "neox", "nova", "mega", "atreseries", "fdf", "energy", "divinity", "boing",
    "bemad", "clan", "teledeporte", "dmax", "dkiss", "ten", "paramount",
    "trece", "real madrid tv", "gol play", "telemadrid", "canal sur", "etb 1", "etb 2",
}

OPEN_INT_KEYWORDS = (
    "int", "internacional", "europa", "sat", "exterior", "global", "world",
    "cat", "net", "24h", "24 horas", "youtube", "parlamento", "negocios",
    "extremadura", "galicia", "andalucia", "aragon", "rtpi", "france 24",
)


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text.lower()).strip()


def slugify(text: str) -> str:
    s = normalize(text)
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s or "channel"


def make_short_code(name: str) -> str:
    words = [w for w in re.split(r"[^A-Za-z0-9]+", name or "") if w]
    if not words:
        return "TV"
    if len(words) == 1:
        return words[0][:4].upper()
    return "".join(w[0] for w in words[:3]).upper()[:4]


def is_likely_geo_blocked(name: str, country: str, explicit_geo: bool = False) -> bool:
    n = normalize(name)
    if any(k in n for k in OPEN_INT_KEYWORDS):
        return False
    if country == "FR":
        return False
    if explicit_geo:
        return True
    if country == "ES":
        for kw in KNOWN_GEO_ES:
            if n == kw or n.startswith(kw + " "):
                return True
    return False


DEAD_STREAM_PATTERNS = (
    "telemadridhls2-live-hls.secure2.footprint.net",
    "telemadrid-23.secure2.footprint.net",
    "cartv.streaming.aranova.es",
    "aranova.es",
    "rbmn-live.akamaized.net/hls/live/590964/borb-at/master.m3u8",
)


def is_known_dead_url(url: str) -> bool:
    low = (url or "").lower()
    return any(p in low for p in DEAD_STREAM_PATTERNS)


def check_hls_status(url: str, timeout: int = 7) -> str:
    """Retourne 'ALIVE' (HTTP 200+M3U8), 'MAYBE_GEO' (HTTP 403/451 possible blocage IP Azure US) ou 'DEAD' (404/DNS/DRM)."""
    if not url or not url.startswith("http") or is_known_dead_url(url):
        return "DEAD"
    try:
        req_headers = dict(HEADERS)
        low_u = url.lower()
        if "rtp.pt" in low_u:
            req_headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:132.0) Gecko/20100101 Firefox/132.0"
            req_headers["Origin"] = "https://www.rtp.pt"
            req_headers["Referer"] = "https://www.rtp.pt/play/"
        elif "cartv.es" in low_u and "aranova.es" not in low_u and "netplus.ch" not in low_u:
            req_headers["Origin"] = "https://www.cartv.es"
            req_headers["Referer"] = "https://www.cartv.es/"
        elif "rtve.es" in low_u or "rtvelivestream" in low_u:
            req_headers["Referer"] = "https://www.rtve.es/play/"
        elif "netplus.ch" in low_u:
            req_headers["Origin"] = "https://www.netplus.ch"
            req_headers["Referer"] = "https://www.netplus.ch/"
        elif "interactvty.pro" in low_u or "canalsur" in low_u:
            req_headers["Origin"] = "https://www.canalsurmas.es"
            req_headers["Referer"] = "https://www.canalsurmas.es/"

        r = requests.get(url, headers=req_headers, timeout=timeout, stream=True, allow_redirects=True)
        code = r.status_code
        if code in (401, 403, 451):
            r.close()
            return "MAYBE_GEO"
        if code in (404, 410):
            r.close()
            return "DEAD"
        if code not in (200, 206):
            r.close()
            return "TIMEOUT"
        ctype = (r.headers.get("Content-Type") or "").lower()
        if "text/html" in ctype or "application/xhtml" in ctype:
            r.close()
            return "DEAD"
        chunk = next(r.iter_content(chunk_size=4096), b"")
        r.close()
        text = chunk.decode("utf-8", errors="ignore").lstrip()
        if text.startswith("<") and "<MPD" not in text.upper():
            return "DEAD"
        up = text.upper()
        if "SAMPLE-AES" in up or "WIDEVINE" in up:
            return "DEAD"
        if ("#EXTM3U" in text) or ("<MPD" in up):
            return "ALIVE"
        return "DEAD"
    except Exception:
        return "TIMEOUT"


def check_hls_alive(url: str) -> bool:
    return check_hls_status(url) == "ALIVE"


def resolve_youtube_live(
    channel_id: Optional[str],
    handle: Optional[str] = None,
    exclude_keywords: Optional[List[str]] = None
) -> Dict[str, Any]:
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

    streams_urls = []
    if channel_id:
        streams_urls.append(f"https://www.youtube.com/channel/{channel_id}/live?ucbcb=1")
    if handle:
        streams_urls.append(f"https://www.youtube.com/{handle}/live?ucbcb=1")
        streams_urls.append(f"https://www.youtube.com/{handle}/streams?ucbcb=1")
    if channel_id:
        streams_urls.append(f"https://www.youtube.com/channel/{channel_id}/streams?ucbcb=1")

    for url in streams_urls:
        try:
            resp = requests.get(url, headers=YT_HEADERS, timeout=10)
            if resp.status_code != 200:
                continue
            html = resp.text
            if not result["channel_id"]:
                cid_m = re.search(r'"externalId":"(UC[a-zA-Z0-9_-]{22})"', html)
                if cid_m:
                    result["channel_id"] = cid_m.group(1)
                    result["embed_url"] = (
                        f"https://www.youtube.com/embed/live_stream?channel={result['channel_id']}&autoplay=1&playsinline=1"
                    )
            # Détection directe sur /live?ucbcb=1 (canonical watch?v=... + isLiveNow/isLive)
            if "/live" in url and ('"isLive":true' in html or '"isLiveNow":true' in html):
                m_can = re.search(r'<link[^>]+rel="canonical"[^>]+href="https://www\.youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})"', html)
                if m_can:
                    vid = m_can.group(1)
                    title_m = re.search(r'<title>([^<]{1,180})</title>', html)
                    nt = normalize(title_m.group(1) if title_m else "")
                    if not any(ex in nt for ex in exclude):
                        result["video_id"] = vid
                        result["watch_url"] = f"https://www.youtube.com/watch?v={vid}"
                        result["embed_url"] = f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1"
                        result["is_live"] = True
                        return result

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
        except Exception:
            pass

    live_urls = []
    if channel_id:
        live_urls.append(f"https://www.youtube.com/channel/{channel_id}/live")
    if handle:
        live_urls.append(f"https://www.youtube.com/{handle}/live")

    for url in live_urls:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=9)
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
        except Exception:
            pass

    return result


def parse_m3u(content: str, country: str, source_name: str, skip_radio: bool = True) -> List[Dict[str, Any]]:
    channels = []
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    current_meta: Optional[Dict[str, Any]] = None

    for line in lines:
        if line.startswith("#EXTINF:"):
            tvg_id = re.search(r'tvg-id="([^"]*)"', line)
            tvg_logo = re.search(r'tvg-logo="([^"]*)"', line)
            group = re.search(r'group-title="([^"]*)"', line)
            raw_name = line.split(",")[-1].strip()
            group_str = group.group(1) if group else country

            if skip_radio and ("radio" in normalize(group_str) or "rádio" in normalize(group_str)):
                current_meta = None
                continue

            geo_hint = "geo-blocked" in raw_name.lower() or "drm" in raw_name.lower()
            clean_name = re.sub(r"\s*\([^)]*p\)", "", raw_name)
            clean_name = re.sub(r"\s*\[[^\]]*\]", "", clean_name)
            clean_name = re.sub(r"\s*\(DRM\)", "", clean_name, flags=re.IGNORECASE).strip()

            current_meta = {
                "country": country,
                "name": clean_name or raw_name,
                "epg_id": tvg_id.group(1) if tvg_id else "",
                "logo": tvg_logo.group(1) if tvg_logo else "",
                "region": group_str,
                "web": "",
                "replay_url": "",
                "geo_hint": geo_hint,
                "source": source_name,
            }
        elif not line.startswith("#") and current_meta:
            url = line.split("|")[0].strip()
            if not url.startswith("http"):
                current_meta = None
                continue
            fmt = "youtube" if ("youtube.com" in url or "youtu.be" in url) else ("dash" if ".mpd" in url else "hls")
            current_meta["streams"] = [{"url": url, "format": fmt, "source": source_name}]
            geo = is_likely_geo_blocked(current_meta["name"], country, current_meta.pop("geo_hint", False))
            current_meta["geo_es"] = geo
            current_meta["required_vpn"] = country if (geo and country in ("ES", "PT", "UK", "CH", "BE", "DE", "IE", "IT")) else None
            channels.append(current_meta)
            current_meta = None
    return channels


def fetch_tdt_spain() -> List[Dict[str, Any]]:
    channels: List[Dict[str, Any]] = []
    try:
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
                        geo = is_likely_geo_blocked(name, "ES", geo_flag)
                        channels.append({
                            "country": "ES",
                            "name": name,
                            "epg_id": ch.get("epg_id") or "",
                            "logo": ch.get("logo") or "",
                            "region": ambit_name,
                            "web": ch.get("web") or "",
                            "replay_url": ch.get("web") or "",
                            "geo_es": geo,
                            "required_vpn": "ES" if geo else None,
                            "streams": streams,
                            "source": "TDTChannels",
                        })
        if channels:
            return channels
    except Exception as e:
        print(f"[ES/TDT] Erreur tv.json: {e}")

    try:
        r = requests.get(TDT_M3U_URL, headers=HEADERS, timeout=20)
        r.raise_for_status()
        return parse_m3u(r.text, "ES", "TDTChannels-M3U")
    except Exception:
        return []


def fetch_m3u_source(url: str, country: str, name: str, limit: int = 0) -> List[Dict[str, Any]]:
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        r.raise_for_status()
        parsed = parse_m3u(r.text, country, name)
        items = parsed[:limit] if limit and limit > 0 else parsed
        print(f"[{country}/{name}] {len(items)} entrées chargées (scan complet A-Z)")
        return items
    except Exception as e:
        print(f"[{country}/{name}] Erreur: {e}")
        return []


def map_category(country: str, region: str, geo_blocked: bool) -> str:
    if country == "PT":
        return "🇵🇹 Portugal — Direct FR" if not geo_blocked else "🇵🇹 Portugal (Auto-VPN PT)"
    if country == "FR":
        return "🇫🇷 France — TNT & Infos"
    if country in ("FOOT", "NHL", "SPORT"):
        return "⚽ Sport"
    if country == "NHL":
        return "🏒 NHL — Hockey"
    r = normalize(region)
    if "general" in r or "nacional" in r or "estatal" in r:
        return "🇪🇸 Espagne (Auto-VPN ES)" if geo_blocked else "🇪🇸 Espagne — Direct FR"
    if any(k in r for k in ["deport", "sport"]):
        return "⚽ Sport ES"
    return f"📍 {region}" if region and normalize(region) not in ("undefined", "spain", "espana", "es") else "🇪🇸 Espagne — Direct FR"


def dedupe_streams(streams: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen, out = set(), []
    for s in streams:
        u = (s.get("url") or "").strip()
        if u and u not in seen:
            seen.add(u)
            out.append(s)
    return out


from urllib.parse import urlparse

_LOGO_CHECK_CACHE: Dict[str, bool] = {}

def check_logo_alive(url: str) -> bool:
    if not url or not url.startswith("http"):
        return False
    if url in _LOGO_CHECK_CACHE:
        return _LOGO_CHECK_CACHE[url]
    try:
        logo_hdrs = dict(HEADERS)
        if "wikimedia.org" in url.lower():
            logo_hdrs["User-Agent"] = "BurraTV/11.4 (https://github.com/SupperFredo/BurraTV)"
        r = requests.get(url, headers=logo_hdrs, timeout=5, stream=True, allow_redirects=True)
        ctype = (r.headers.get("Content-Type") or "").lower()
        ok = r.status_code == 200 and ("image" in ctype or url.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg")))
        r.close()
        _LOGO_CHECK_CACHE[url] = ok
        return ok
    except Exception:
        _LOGO_CHECK_CACHE[url] = False
        return False

def favicon_for_url(web_url: str) -> str:
    if not web_url or not web_url.startswith("http"):
        return ""
    try:
        host = urlparse(web_url).netloc
        if host:
            return f"https://www.google.com/s2/favicons?sz=128&domain={host}"
    except Exception:
        pass
    return ""

def pick_best_verified_logo(candidates: List[str], web_url: str = "") -> str:
    clean = []
    seen = set()
    for c in candidates:
        u = (c or "").strip()
        if u.startswith("http") and u not in seen and "tdtchannels.com/images/tv/" not in u:
            seen.add(u)
            clean.append(u)
    for u in clean:
        if check_logo_alive(u):
            return u
    fav = favicon_for_url(web_url)
    if fav:
        return fav
    return clean[0] if clean else ""

def prefer_logo(current: str, candidate: str) -> str:
    if not candidate or not candidate.startswith("http") or "tdtchannels.com/images/tv/" in candidate:
        return current
    if not current or "tdtchannels.com/images/tv/" in current:
        return candidate
    if "wikimedia.org" in current and "wikimedia.org" not in candidate:
        return candidate
    return current



REPLAY_SOURCES_FILE = ROOT / "core" / "replay_sources.json"

YT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "fr-FR,fr;q=0.9,es-ES;q=0.8,pt-PT;q=0.8,en;q=0.7",
    "Cookie": "CONSENT=PENDING+987; SOCS=CAESHAgBEhJnd3NfMjAyMzA4MTAtMF9SQzIaAmZyIAEaBgiAo_CmBg",
}


def resolve_yt_channel_id(handle: Optional[str]) -> Optional[str]:
    """Résout de façon fiable un @handle YouTube en ID UC... (contourne l'écran de consentement EU)."""
    if not handle:
        return None
    clean_handle = handle.strip()
    if not clean_handle.startswith("@"):
        clean_handle = "@" + clean_handle

    urls = [
        f"https://www.youtube.com/{clean_handle}?ucbcb=1",
        f"https://www.youtube.com/{clean_handle}/videos?ucbcb=1",
    ]
    patterns = [
        r'"externalId":"(UC[a-zA-Z0-9_-]{22})"',
        r'"channelId":"(UC[a-zA-Z0-9_-]{22})"',
        r'<meta\s+itemprop="identifier"\s+content="(UC[a-zA-Z0-9_-]{22})"',
        r'https://www\.youtube\.com/channel/(UC[a-zA-Z0-9_-]{22})',
        r'"browseId":"(UC[a-zA-Z0-9_-]{22})"',
    ]
    for url in urls:
        try:
            r = requests.get(url, headers=YT_HEADERS, timeout=12, allow_redirects=True)
            if r.status_code != 200:
                continue
            html = r.text
            for pat in patterns:
                m = re.search(pat, html)
                if m:
                    return m.group(1)
        except Exception:
            continue
    return None


def fetch_single_replay_feed(src: Dict[str, Any]) -> Dict[str, Any]:
    cid = src.get("channel_id") or resolve_yt_channel_id(src.get("handle"))
    if not cid:
        print(f"[ReplayRSS] Handle non résolu : {src.get('source_name')} ({src.get('handle')})")
        return {"channel_id": None, "items": []}

    rss_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"
    items: List[Dict[str, Any]] = []
    try:
        r = requests.get(rss_url, headers=YT_HEADERS, timeout=12)
        if r.status_code != 200:
            return {"channel_id": cid, "items": []}
        root = ET.fromstring(r.content)
        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "yt": "http://www.youtube.com/xml/schemas/2015",
            "media": "http://search.yahoo.com/mrss/",
        }
        max_n = int(src.get("max_items", 6))
        verified_logo = pick_best_verified_logo([src.get("logo", "")])
        for entry in root.findall("atom:entry", ns)[:max_n]:
            vid_el = entry.find("yt:videoId", ns)
            title_el = entry.find("atom:title", ns)
            pub_el = entry.find("atom:published", ns)
            if vid_el is None or title_el is None:
                continue
            vid = (vid_el.text or "").strip()
            title = (title_el.text or "").strip()
            if not vid or not title:
                continue
            pub_raw = (pub_el.text or "")[:16].replace("T", " ") if pub_el is not None else ""
            items.append({
                "id": f"rv_{vid}",
                "video_id": vid,
                "stream_url": "",
                "title": title,
                "category": src["category"],
                "source_id": src.get("id", ""),
                "source_name": src.get("source_name", src.get("name", "source")),
                "source_logo": verified_logo or src.get("logo", ""),
                "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                "published_at": pub_raw,
                "watch_url": f"https://www.youtube.com/watch?v={vid}",
                "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1",
            })
    except Exception as e:
        print(f"[ReplayRSS] {src.get('source_name')}: {e}")
    return {"channel_id": cid, "items": items}



def fetch_arte_native_replays() -> List[Dict[str, Any]]:
    """Récupère de vrais replays complets ARTE.tv (MP4/HLS directs jouables nativement dans ExoPlayer + hors ligne !)."""
    out: List[Dict[str, Any]] = []
    try:
        r = requests.get("https://api.arte.tv/api/emac/v4/fr/web/zones/MOST_VIEWED/content?limit=15", headers=HEADERS, timeout=12)
        if r.status_code != 200:
            return out
        data = r.json()
        for item in (data.get("value", {}).get("data") or [])[:12]:
            pid = item.get("programId")
            title = (item.get("title") or "").strip()
            if not pid or not title:
                continue
            thumb = ""
            imgs = item.get("mainImage", {}).get("url") or ""
            if imgs:
                thumb = imgs.replace("__SIZE__", "620x350")
            # Résoudre le vrai flux HLS/MP4 via l'API publique ARTE player v2
            stream_url = ""
            try:
                pr = requests.get(f"https://api.arte.tv/api/player/v2/config/fr/{pid}", headers=HEADERS, timeout=8)
                if pr.status_code == 200:
                    streams = pr.json().get("data", {}).get("attributes", {}).get("streams") or []
                    for st in streams:
                        u = st.get("url") or ""
                        if u.startswith("http") and (".m3u8" in u or ".mp4" in u):
                            stream_url = u
                            break
            except Exception:
                pass
            if stream_url:
                out.append({
                    "id": f"arte_{pid}",
                    "video_id": "",
                    "stream_url": stream_url,
                    "title": f"[Complet] {title}",
                    "category": "FR",
                    "source_id": "arte_vod",
                    "source_name": "ARTE.tv Replay Complet",
                    "source_logo": "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/france/arte-fr.png",
                    "thumbnail": thumb,
                    "published_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"),
                    "watch_url": f"https://www.arte.tv/fr/videos/{pid}/",
                    "embed_url": "",
                })
    except Exception as e:
        print(f"[ARTE VOD] {e}")
    print(f"[ARTE VOD] {len(out)} replays complets MP4/HLS natifs ajoutés")
    return out


def fetch_rtve_native_replays() -> List[Dict[str, Any]]:
    """Récupère les derniers replays publics RTVE Play (La 1, La 2, Teledeporte) avec miniatures HD."""
    out: List[Dict[str, Any]] = []
    try:
        r = requests.get("https://www.rtve.es/api/videos.json?size=15", headers=HEADERS, timeout=12)
        if r.status_code != 200:
            return out
        items = (r.json().get("page", {}).get("items") or [])[:12]
        for it in items:
            vid_id = str(it.get("id") or "").strip()
            title = (it.get("longTitle") or it.get("title") or "").strip()
            if not vid_id or not title:
                continue
            thumb = (it.get("thumbnail") or "").strip()
            page_url = (it.get("htmlUrl") or "").strip()
            # Essayer de trouver un flux MP4/HLS public dans qualities si présent
            stream_url = ""
            for q in (it.get("qualities") or []):
                u = (q.get("filePath") or "").strip()
                if u.startswith("http") and (".m3u8" in u or ".mp4" in u):
                    stream_url = u
                    break
            if stream_url:
                out.append({
                    "id": f"rtve_{vid_id}",
                    "video_id": "",
                    "stream_url": stream_url,
                    "title": f"[RTVE] {title}",
                    "category": "ES",
                    "source_id": "rtve_vod",
                    "source_name": "RTVE Play Complet",
                    "source_logo": "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/spain/la-1-es.png",
                    "thumbnail": thumb,
                    "published_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"),
                    "watch_url": page_url,
                    "embed_url": "",
                })
    except Exception as e:
        print(f"[RTVE VOD] {e}")
    print(f"[RTVE VOD] {len(out)} replays directs RTVE ajoutés")
    return out


def build_foot_highlights_feed() -> List[Dict[str, Any]]:
    """Génère docs/data/foot_highlights.json (résumés foot français récents, 30j max) toutes les 6h."""
    sources = [
        ("@CANALPLUSSport", "Canal+ Sport", "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/france/canal-plus-sport-fr.png", "UCL"),
        ("@CANALPLUSFoot", "Canal+ Foot", "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/france/canal-plus-foot-fr.png", "UCL"),
        ("@beINSPORTSFrance", "beIN SPORTS FR", "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/france/bein-sports-1-fr.png", "L1"),
        ("@RMCSport", "RMC Sport", "https://www.google.com/s2/favicons?sz=128&domain=rmcsport.bfmtv.com", "UCL"),
        ("@Telefoot", "Téléfoot", "https://www.google.com/s2/favicons?sz=128&domain=tf1.fr", "INTL"),
        ("@equipedefrance", "Équipe de France", "https://www.google.com/s2/favicons?sz=128&domain=fff.fr", "INTL"),
        ("@lequipe", "L'Équipe", "https://raw.githubusercontent.com/tv-logo/tv-logos/main/countries/france/la-chaine-lequipe-fr.png", "L1"),
        ("@Ligue1", "Ligue 1 Officiel", "https://www.google.com/s2/favicons?sz=128&domain=ligue1.fr", "L1"),
        ("@DAZNFrance", "DAZN France", "https://www.google.com/s2/favicons?sz=128&domain=dazn.com", "L1"),
    ]
    excl = ("#short", "shorts", "ea fc", "fc 25", "fc 26", "fifa 2", "efootball", "pronostic", "rugby", "top 14", "formule 1", "motogp", "nba", "ufc", "mma", "tennis", "cyclisme", "nhl", "hockey")
    pos = ("resume", "highlights", "buts", "match", "ligue des champions", "champions league", "europa", "conference", "premier league", "ligue 1", "coupe de france", "equipe de france", "bleus", "mondial", "nations", "psg", "marseille", "lyon", "monaco", "lille", "lens", "arsenal", "liverpool", "chelsea", "manchester", "real madrid", "barcelone", "bayern", "inter", "juventus", "benfica", "porto", "sporting")
    now_ms = int(datetime.now(timezone.utc).timestamp() * 1000)
    cutoff_ms = now_ms - 30 * 24 * 3600 * 1000
    items: List[Dict[str, Any]] = []
    seen = set()

    def _classify(t_norm: str, default_c: str) -> str:
        if any(k in t_norm for k in ("ligue des champions", "champions league", "ucl", "ldc")):
            return "UCL"
        if any(k in t_norm for k in ("europa league", "conference league", "uel")):
            return "UEL"
        if any(k in t_norm for k in ("premier league", "arsenal", "liverpool", "chelsea", "manchester", "tottenham")):
            return "PL"
        if any(k in t_norm for k in ("equipe de france", "les bleus", "coupe du monde", "mondial", "nations", "euro 20")):
            return "INTL"
        if any(k in t_norm for k in ("ligue 1", "coupe de france", "psg", "marseille", "lyon", "monaco", "lille")):
            return "L1"
        return default_c

    ns = {"atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "media": "http://search.yahoo.com/mrss/"}
    for handle, name, logo, def_c in sources:
        cid = resolve_yt_channel_id(handle)
        if not cid:
            continue
        try:
            r = requests.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}", headers=YT_HEADERS, timeout=10)
            if r.status_code != 200:
                continue
            root = ET.fromstring(r.content)
            for entry in root.findall("atom:entry", ns)[:12]:
                vid_el = entry.find("yt:videoId", ns)
                title_el = entry.find("atom:title", ns)
                pub_el = entry.find("atom:published", ns)
                vid = (vid_el.text or "").strip() if vid_el is not None else ""
                title = (title_el.text or "").strip() if title_el is not None else ""
                pub = (pub_el.text or "").strip() if pub_el is not None else ""
                if len(vid) != 11 or vid in seen or not title:
                    continue
                tn = normalize(title)
                if any(e in tn for e in excl):
                    continue
                if not any(p in tn for p in pos):
                    continue
                try:
                    dt = datetime.fromisoformat(pub.replace("Z", "+00:00"))
                    pub_ms = int(dt.timestamp() * 1000)
                except Exception:
                    pub_ms = now_ms
                if pub_ms < cutoff_ms:
                    continue
                seen.add(vid)
                items.append({
                    "id": f"fh_{vid}",
                    "videoId": vid,
                    "title": title,
                    "channelName": name,
                    "channelLogo": logo,
                    "competition": _classify(tn, def_c),
                    "publishedAtMs": pub_ms,
                    "publishedIso": pub,
                    "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                    "durationSeconds": 180,
                })
        except Exception:
            continue
    items.sort(key=lambda x: x["publishedAtMs"], reverse=True)
    return items[:100]

def fetch_all_native_replays() -> Dict[str, Any]:
    if not REPLAY_SOURCES_FILE.exists():
        return {"videos": [], "resolved_sources": []}
    sources = json.loads(REPLAY_SOURCES_FILE.read_text(encoding="utf-8"))
    all_vids: List[Dict[str, Any]] = []
    resolved_sources: List[Dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = {pool.submit(fetch_single_replay_feed, s): s for s in sources}
        for fut in as_completed(futures):
            src = futures[fut]
            try:
                res = fut.result()
                all_vids.extend(res.get("items", []))
                if res.get("channel_id"):
                    resolved_sources.append({
                        "id": src.get("id", ""),
                        "category": src["category"],
                        "source_name": src.get("source_name", src.get("name", "source")),
                        "channel_id": res["channel_id"],
                        "logo": src.get("logo", ""),
                    })
            except Exception:
                pass

    all_vids.extend(fetch_arte_native_replays())
    all_vids.extend(fetch_rtve_native_replays())
    seen = set()
    unique = []
    for v in sorted(all_vids, key=lambda x: x.get("published_at", ""), reverse=True):
        dedup_k = v.get("video_id") or v.get("id")
        if dedup_k and dedup_k not in seen:
            seen.add(dedup_k)
            unique.append(v)
    print(f"[ReplayRSS] {len(unique)} vidéos Replay 100% natives chargées depuis {len(resolved_sources)}/{len(sources)} sources")
    return {"videos": unique, "resolved_sources": resolved_sources}



RADIO_EXCLUDE_HINTS = (
    "radio", "rádio", "antena 1", "antena 2", "antena 3", "rfm", "mega hits",
    "cidade fm", "renascença", "renascenca", "m80", "tsf", "smooth fm",
    "france inter", "france culture", "france bleu", "rtl2", "nrj radio", "skyrock", "nostalgie"
)
SPANISH_FORCE_HINTS = (
    "tve", "rtve", "canal 24 horas", "la 1", "la 2", "teledeporte", "tvg", "galicia",
    "extremadura", "canal sur", "andalucia", "andalucía", "aragon", "aragón",
    "telemadrid", "tv3", "3cat", "etb", "eitb", "antena 3", "lasexta", "telecinco",
    "cuatro", "neox", "nova", "atres", "trece", "real madrid", "barca", "barça",
    "sevilla fc", "betis", "espanol", "español", "castilla", "valencia", "murcia",
    "canarias", "asturias", "navarra", "rioja", "cantabria", "baleares", "ib3", "apunt", "à punt"
)
FRENCH_FORCE_HINTS = (
    "tf1", "france 2", "france 3", "france 4", "france 5", "franceinfo", "france 24",
    "m6", "w9", "tmc", "tfx", "cnews", "bfm", "lci", "arte fr", "tv5monde", "gulli", "6ter", "rmc decouverte"
)
PORTUGUESE_FORCE_HINTS = (
    "rtp", "sic", "tvi", "cnn portugal", "cmtv", "porto canal", "canal 11", "sport tv",
    "beira baixa", "kuriakos", "cancao nova", "canção nova", "artv", "a bola", "benfica", "sporting", "noticias ao minuto"
)
SPORT_FORCE_HINTS = (
    "sport", "foot", "futebol", "futbol", "fútbol", "soccer", "nhl", "hockey", "nba",
    "basket", "tennis", "f1", "formula 1", "motogp", "racing", "motorsport", "ufc", "boxe",
    "boxing", "mma", "rugby", "golf", "cycling", "eurosport", "bein", "dazn", "red bull",
    "fifa", "uefa", "teledeporte", "gol play", "real madrid tv", "canal 11", "l'equipe", "lequipe",
    "tva sports", "rds", "sky sports", "premier league", "laliga", "serie a", "bundesliga"
)

def sanitize_strict_country(name: str, group: str, url: str, default_country: str) -> Optional[str]:
    low = f"{name} {group}".lower()
    url_low = url.lower()
    if any(r in low for r in RADIO_EXCLUDE_HINTS) or "radio" in group.lower():
        return None
    if default_country in ("FOOT", "NHL", "SPORT") or any(s in low for s in SPORT_FORCE_HINTS):
        return "SPORT"
    if default_country == "PT":
        if any(es in low for es in SPANISH_FORCE_HINTS) or ".es/" in url_low:
            if not any(pt in low for pt in PORTUGUESE_FORCE_HINTS):
                return "ES"
        if any(fr in low for fr in FRENCH_FORCE_HINTS):
            return "FR"
        foreign_noise = (
            "al jazeera", "cgtn", "nhk", "dw ", "deutsche welle", "euronews en",
            "bbc world", "cnn int", "bloomberg", "cnbc", "sky news", "france 24 en",
            "telesur", "cubavision", "record tv", "globo", "sbt", "band "
        )
        if any(fn in low for fn in foreign_noise):
            return None
    if default_country == "ES":
        if any(pt in low for pt in PORTUGUESE_FORCE_HINTS) and "real madrid" not in low:
            return "PT"
        if any(fr in low for fr in FRENCH_FORCE_HINTS):
            return "FR"
    if default_country == "FR":
        if any(pt in low for pt in PORTUGUESE_FORCE_HINTS):
            return "PT"
        if any(es in low for es in SPANISH_FORCE_HINTS):
            return "ES"
    return default_country


def enrich_beira_baixa_channel(p: Dict[str, Any], yt_info: Optional[Dict[str, Any]], yt_streams: List[Dict[str, Any]]) -> Tuple[Optional[Dict[str, Any]], List[Dict[str, Any]], str]:
    """Résout le dernier direct / la dernière émission de Beira Baixa TV (@BeiraBaixaTv + WP API beirabaixatv.pt)."""
    web_url = p.get("web_player", "https://www.beirabaixatv.pt/")
    # 1. Chercher le dernier article "EM DIRETO: BEIRA BAIXA TV" sur beirabaixatv.pt
    try:
        r = requests.get("https://www.beirabaixatv.pt/wp-json/wp/v2/posts?search=em+direto&per_page=1", headers=HEADERS, timeout=10)
        if r.status_code == 200:
            posts = r.json()
            if isinstance(posts, list) and posts:
                link = (posts[0].get("link") or "").strip()
                if link.startswith("http"):
                    web_url = link
                # Si l'article embarque une vidéo YouTube, l'extraire !
                content_html = (posts[0].get("content", {}).get("rendered") or "")
                m_yt = re.search(r'(?:youtube\.com/embed/|youtu\.be/|youtube\.com/watch\?v=)([a-zA-Z0-9_-]{11})', content_html)
                if m_yt:
                    vid = m_yt.group(1)
                    # Ne jamais marquer un ancien replay WordPress (ex: Missa do Galo) comme "YouTube Live" si la chaîne n'est pas en direct !
                    is_actually_live = bool(yt_info and yt_info.get("is_live") and yt_info.get("video_id") == vid)
                    if not (yt_info and yt_info.get("is_live")):
                        yt_info = {
                            "channel_id": (yt_info or {}).get("channel_id"),
                            "video_id": vid,
                            "watch_url": f"https://www.youtube.com/watch?v={vid}",
                            "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1",
                            "is_live": is_actually_live,
                        }
                        yt_streams = [{"url": yt_info["watch_url"], "format": "youtube", "source": "BeiraBaixa-VOD", "verified": is_actually_live}]
                    return yt_info, yt_streams, web_url
    except Exception:
        pass

    # 2. Si @BeiraBaixaTv n'est pas en live 24/7, charger la dernière vidéo RSS pour éviter "Vidéo non disponible" !
    if not (yt_info and yt_info.get("video_id")):
        cid = (yt_info or {}).get("channel_id") or resolve_yt_channel_id("@BeiraBaixaTv")
        if cid:
            try:
                rr = requests.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}", headers=YT_HEADERS, timeout=10)
                if rr.status_code == 200:
                    mv = re.search(r"<yt:videoId>([a-zA-Z0-9_-]{11})</yt:videoId>", rr.text)
                    if mv:
                        vid = mv.group(1)
                        yt_info = {
                            "channel_id": cid,
                            "video_id": vid,
                            "watch_url": f"https://www.youtube.com/watch?v={vid}",
                            "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&playsinline=1",
                            "is_live": False,
                        }
                        yt_streams = [{"url": yt_info["watch_url"], "format": "youtube", "source": "BeiraBaixa-YouTube", "verified": True}]
            except Exception:
                pass
    return yt_info, yt_streams, web_url


def _extract_m3u8_urls(html: str) -> List[str]:
    norm = html.replace("\\/", "/").replace("&amp;", "&")
    found = re.findall(r'https?://[^\s"\'<>\\]+\.m3u8(?:\?[^\s"\'<>\\]*)?', norm, flags=re.IGNORECASE)
    out = []
    for u in found:
        u = u.rstrip(",;)]")
        if u not in out and not is_known_dead_url(u):
            out.append(u)
    return out


def fetch_official_page_hls(channel_id: str) -> List[Dict[str, Any]]:
    """Extrait les flux .m3u8 frais depuis les pages officielles RTP Play, CARTV Aragón et Telemadrid INT."""
    rtp_map = {
        "rtp_1": "rtp1",
        "rtp_2": "rtp2",
        "rtp_3": "rtp3",
        "rtp_internacional": "rtpinternacional",
        "rtp_acores": "rtpacores",
        "rtp_madeira": "rtpmadeira",
    }
    urls: List[str] = []
    try:
        if channel_id in rtp_map:
            slug = rtp_map[channel_id]
            rtp_headers = dict(HEADERS)
            rtp_headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:132.0) Gecko/20100101 Firefox/132.0"
            rtp_headers["Referer"] = "https://www.rtp.pt/play/"

            def _try_decode_rtp(raw_val: str) -> None:
                if not raw_val:
                    return
                u0 = unquote(raw_val.replace("\\/", "/")).strip()
                if u0.startswith("http") and ".m3u8" in u0.lower():
                    urls.append(u0)
                    return
                try:
                    dec = unquote(base64.b64decode(raw_val.strip()).decode("utf-8", errors="ignore")).strip()
                    if dec.startswith("http") and ".m3u8" in dec.lower():
                        urls.append(dec)
                except Exception:
                    pass

            for rtp_page in (f"https://www.rtp.pt/play/direto/{slug}", f"https://www.rtp.pt/play/direto/{slug}?mobile=1"):
                r = requests.get(rtp_page, headers=rtp_headers, timeout=10)
                if r.status_code != 200:
                    continue
                html = r.text
                urls.extend(_extract_m3u8_urls(html))
                for m in re.finditer(r'atob\s*\(\s*(?:decodeURIComponent\s*\(\s*)?\[([^\]]+)\]\s*\.join\s*\(\s*["\']([^"\']*)["\']\s*\)\s*\)?\s*\)', html):
                    joined = m.group(2).join(re.findall(r'["\']([^"\']*)["\']', m.group(1)))
                    _try_decode_rtp(joined)
                for m in re.finditer(r'decodeURIComponent\s*\(\s*\[([^\]]+)\]\s*\.join\s*\(\s*["\']([^"\']*)["\']\s*\)\s*\)', html):
                    joined = m.group(2).join(re.findall(r'["\']([^"\']*)["\']', m.group(1)))
                    _try_decode_rtp(joined)
                for m in re.finditer(r'atob\s*\(\s*(?:decodeURIComponent\s*\(\s*)?["\']([A-Za-z0-9+/=%_-]{20,})["\']\s*\)?\s*\)', html):
                    _try_decode_rtp(m.group(1))
                for m in re.finditer(r'(?:hls|hls_url|file)\s*[:=]\s*(?:decodeURIComponent\s*\(\s*)?(?:atob\s*\(\s*)?\[([^\]]+)\](?:\s*\.join\s*\(\s*["\']([^"\']*)["\']\s*\))?', html):
                    parts = re.findall(r'["\']([^"\']*)["\']', m.group(1))
                    sep = m.group(2) or ""
                    if parts:
                        _try_decode_rtp(sep.join(parts))
                        if not sep:
                            _try_decode_rtp("/".join(parts))
                for m in re.finditer(r'(?:hls|hls_url|file)\s*[:=]\s*["\']([^"\']{16,})["\']', html):
                    _try_decode_rtp(m.group(1))
                if urls:
                    break
        elif channel_id == "aragon_tv_int":
            for page in ("https://www.cartv.es/aragonnoticias/directo", "https://www.aragontelevision.es/directo"):
                r = requests.get(page, headers=HEADERS, timeout=10)
                if r.status_code == 200:
                    urls.extend(_extract_m3u8_urls(r.text))
                    if urls:
                        break
        elif channel_id == "telemadrid_int":
            r = requests.get("https://www.telemadrid.es/emision-en-directo-telemadrid-int/", headers=HEADERS, timeout=10)
            if r.status_code == 200:
                urls.extend(_extract_m3u8_urls(r.text))
        elif channel_id in ("sport_teledeporte_es", "la1_rtve_es", "tve_24h"):
            rtve_pages = {
                "sport_teledeporte_es": ("https://www.rtve.es/play/videos/directo/deportes/tdp/", "https://ztnr.rtve.es/ztnr/1712295.m3u8"),
                "la1_rtve_es": ("https://www.rtve.es/play/videos/directo/canales-lineales/la-1/", "https://ztnr.rtve.es/ztnr/1688877.m3u8"),
                "tve_24h": ("https://www.rtve.es/play/videos/directo/canales-lineales/24h/", "https://ztnr.rtve.es/ztnr/1694255.m3u8"),
            }
            page_url, fallback_ztnr = rtve_pages[channel_id]
            rtve_headers = dict(HEADERS)
            rtve_headers["Referer"] = "https://www.rtve.es/play/"
            r = requests.get(page_url, headers=rtve_headers, timeout=10)
            if r.status_code == 200:
                urls.extend(_extract_m3u8_urls(r.text))
            if fallback_ztnr not in urls:
                urls.append(fallback_ztnr)
        elif channel_id in ("sic_pt", "sic_noticias", "foot_sic_uel_pt"):
            sic_pages = (
                ("https://sicnoticias.pt/direto/", "https://opto.sic.pt/")
                if channel_id == "sic_noticias"
                else ("https://sic.pt/direto/", "https://opto.sic.pt/")
            )
            sic_headers = dict(HEADERS)
            sic_headers["Referer"] = "https://opto.sic.pt/"
            for sp in sic_pages:
                r = requests.get(sp, headers=sic_headers, timeout=9)
                if r.status_code == 200:
                    urls.extend(_extract_m3u8_urls(r.text))
                    if urls:
                        break
    except Exception:
        pass
    seen = set()
    res = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            res.append({"url": u, "format": "hls", "source": "Official-Page"})
    return res

def build() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    priorities = json.loads(PRIORITY_FILE.read_text(encoding="utf-8"))
    replays = json.loads(REPLAYS_FILE.read_text(encoding="utf-8"))
    for rp in replays:
        rp["logo"] = pick_best_verified_logo([rp.get("logo", "")], rp.get("url", ""))

    all_raw: List[Dict[str, Any]] = []
    # Scan COMPLET A-Z de toutes les sources pour ne rater aucune chaîne prioritaire (Telemadrid, TV3, TVG, RTP, SIC, TVI, Teledeporte, Red Bull...)
    all_raw.extend(fetch_tdt_spain())
    all_raw.extend(fetch_m3u_source(FREE_TV_ES_URL, "ES", "Free-TV-ES", limit=0))
    all_raw.extend(fetch_m3u_source(IPTV_ORG_ES_URL, "ES", "IPTV-org-ES", limit=0))

    all_raw.extend(fetch_m3u_source(M3UPT_URL, "PT", "M3UPT", limit=0))
    all_raw.extend(fetch_m3u_source(FREE_TV_PT_URL, "PT", "Free-TV-PT", limit=0))
    all_raw.extend(fetch_m3u_source(IPTV_ORG_PT_URL, "PT", "IPTV-org-PT", limit=0))

    all_raw.extend(fetch_m3u_source(FREE_TV_FR_URL, "FR", "Free-TV-FR", limit=0))
    all_raw.extend(fetch_m3u_source(IPTV_ORG_FR_URL, "FR", "IPTV-org-FR", limit=0))
    all_raw.extend(fetch_m3u_source(SCHUMIJO_FR_URL, "FR", "Schumijo-FR", limit=0))

    sports_raw = fetch_m3u_source(IPTV_ORG_SPORTS_URL, "SPORT", "IPTV-org-Sport", limit=0)
    for sp in sports_raw:
        first_sp_u = sp["streams"][0]["url"] if sp.get("streams") else ""
        if is_russian_or_cyrillic(sp.get("name", ""), first_sp_u):
            sp["country"] = "RU"
            continue
        sp["country"] = "SPORT"
        all_raw.append(sp)

    intl_priority_pool: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(fetch_m3u_source, u, c, nm, 0) for (u, c, nm) in EXTRA_DAILY_PRIORITY_M3US]
        for fut in as_completed(futs):
            try:
                for row in fut.result():
                    fu = row["streams"][0]["url"] if row.get("streams") else ""
                    if not is_russian_or_cyrillic(row.get("name", ""), fu):
                        intl_priority_pool.append(row)
            except Exception:
                pass
    print(f"[DAILY-SCAN] {len(intl_priority_pool)} flux internationaux non-russes scannes pour enrichir les chaines.")

    merged_map: Dict[str, Dict[str, Any]] = {}
    for ch in all_raw:
        first_u = ch["streams"][0]["url"] if ch.get("streams") else ""
        strict_c = sanitize_strict_country(ch.get("name", ""), ch.get("region", ""), first_u, ch["country"])
        if not strict_c:
            continue
        ch["country"] = strict_c
        c = strict_c
        if is_russian_or_cyrillic(ch.get("name", ""), first_u):
            continue
        key = f"{c}:{canonical_channel_group_key(ch['name'])}"
        if not normalize(ch["name"]):
            continue
        if key not in merged_map:
            merged_map[key] = {
                "id": f"{c.lower()}_{slugify(ch['name'])}",
                "rank": 999,
                "country": c,
                "required_vpn": ch.get("required_vpn"),
                "name": clean_display_name(ch["name"]),
                "short_code": make_short_code(ch["name"]),
                "category": map_category(c, ch.get("region", ""), ch.get("geo_es", False)),
                "region": ch.get("region", c),
                "epg_id": ch.get("epg_id", ""),
                "logo": ch.get("logo", ""),
                "web_player": ch.get("web", ""),
                "replay_url": ch.get("replay_url", ""),
                "works_in_france": not ch.get("geo_es", False),
                "geo_es": ch.get("geo_es", False),
                "streams": list(ch.get("streams", [])),
                "youtube": None,
                "is_priority": False,
            }
        else:
            ex = merged_map[key]
            ex["streams"].extend(ch.get("streams", []))
            ex["logo"] = prefer_logo(ex["logo"], ch.get("logo", ""))
            if not ex["epg_id"] and ch.get("epg_id"):
                ex["epg_id"] = ch["epg_id"]
            if not ex["web_player"] and ch.get("web"):
                ex["web_player"] = ch["web"]

    final_channels: List[Dict[str, Any]] = []
    consumed_keys = set()

    for p in priorities:
        country = p["country"]
        live_discovered: List[Dict[str, Any]] = []
        logo_candidates: List[str] = []
        if p.get("logo"):
            logo_candidates.append(p["logo"])
        for lfb in p.get("logo_fallbacks", []):
            if lfb:
                logo_candidates.append(lfb)
        found_epg = p.get("epg_id", "")

        excl_kw = [normalize(ek) for ek in p.get("exclude_keywords", []) if ek]
        excl_url_pats = [ep.lower() for ep in p.get("exclude_url_patterns", []) if ep]
        pref_url_pats = [pp.lower() for pp in p.get("prefer_url_patterns", []) if pp]

        for kw in p.get("match_keywords", []):
            nkw = normalize(kw)
            for key, item in merged_map.items():
                item_country, item_nname = key.split(":", 1)
                # Autoriser les chaînes FR (ex: TF1) à capter leurs flux HLS depuis les listes CH/BE (taguées SPORT)
                if item_country != country and country != "SPORT" and not (country == "FR" and item_country == "SPORT"):
                    continue
                if excl_kw and any(ek in item_nname for ek in excl_kw):
                    continue
                if nkw == item_nname or (len(nkw) >= 5 and nkw in item_nname):
                    for st_item in item["streams"]:
                        u_low = (st_item.get("url") or "").lower()
                        if excl_url_pats and any(ep in u_low for ep in excl_url_pats):
                            continue
                        live_discovered.append(st_item)
                    if not found_epg and item["epg_id"]:
                        found_epg = item["epg_id"]
                    if item.get("logo"):
                        logo_candidates.append(item["logo"])
                    if nkw == item_nname or nkw == canonical_channel_group_key(item["name"]) or (len(nkw) >= 5 and nkw in item_nname):
                        consumed_keys.add(key)

            for irow in intl_priority_pool:
                inname = canonical_channel_group_key(irow.get("name", ""))
                if not inname:
                    continue
                if excl_kw and any(ek in inname for ek in excl_kw):
                    continue
                if nkw == inname or (len(nkw) >= 5 and nkw in inname):
                    for st_item in irow.get("streams", []):
                        if st_item.get("format") not in ("hls", "dash"):
                            continue
                        u_low = (st_item.get("url") or "").lower()
                        if is_russian_or_cyrillic(irow.get("name", ""), u_low):
                            continue
                        if excl_url_pats and any(ep in u_low for ep in excl_url_pats):
                            continue
                        live_discovered.append(st_item)

        found_logo = p["logo"] if (p.get("lock_logo") and p.get("logo")) else pick_best_verified_logo(logo_candidates, p.get("web_player", ""))

        fallback_streams = [
            {"url": fb, "format": "hls", "source": "BurraTV-Fallback"}
            for fb in p.get("fallback_hls", [])
        ]

        yt_info = None
        yt_streams: List[Dict[str, Any]] = []
        if p.get("youtube_channel_id") or p.get("youtube_handle"):
            cand_yt = resolve_youtube_live(
                p.get("youtube_channel_id"),
                p.get("youtube_handle"),
                p.get("youtube_exclude_keywords")
            )
            if cand_yt and p.get("always_youtube_live") and (cand_yt.get("channel_id") or p.get("youtube_channel_id")):
                cid = cand_yt.get("channel_id") or p.get("youtube_channel_id")
                cand_yt["channel_id"] = cid
                cand_yt["is_live"] = True
                if not cand_yt.get("embed_url"):
                    cand_yt["embed_url"] = f"https://www.youtube.com/embed/live_stream?channel={cid}&autoplay=1&playsinline=1"
                if not cand_yt.get("watch_url"):
                    cand_yt["watch_url"] = f"https://www.youtube.com/channel/{cid}/live"
            if cand_yt and cand_yt.get("is_live") and (cand_yt.get("video_id") or cand_yt.get("channel_id")):
                yt_info = cand_yt
                if yt_info.get("watch_url"):
                    yt_streams.append({
                        "url": yt_info["watch_url"],
                        "format": "youtube",
                        "source": "YouTube-Official",
                        "verified": True,
                    })
        resolved_web_player = p.get("web_player", "")
        if p["id"] == "beira_baixa_tv":
            yt_info, yt_streams, resolved_web_player = enrich_beira_baixa_channel(p, yt_info, yt_streams)

        official_scraped = fetch_official_page_hls(p["id"])
        hls_candidates = dedupe_streams(
            [
                s for s in (official_scraped + live_discovered + fallback_streams)
                if s["format"] in ("hls", "dash")
                and not is_known_dead_url(s["url"])
                and not (excl_url_pats and any(ep in (s["url"] or "").lower() for ep in excl_url_pats))
            ]
        )
        yt_discovered = [s for s in live_discovered if s["format"] == "youtube" and ("watch?v=" in (s.get("url") or "") or "youtu.be/" in (s.get("url") or ""))]
        all_yt = dedupe_streams([s for s in (yt_streams + yt_discovered) if s.get("verified") or "watch?v=" in (s.get("url") or "")])

        verified_hls, maybe_geo_hls = [], []
        if hls_candidates:
            status_by_url: Dict[str, str] = {}
            with ThreadPoolExecutor(max_workers=6) as pool:
                futures = {pool.submit(check_hls_status, s["url"]): s["url"] for s in hls_candidates}
                for fut in as_completed(futures):
                    u_checked = futures[fut]
                    try:
                        status_by_url[u_checked] = fut.result()
                    except Exception:
                        status_by_url[u_checked] = "TIMEOUT"

            for s in hls_candidates:
                st = status_by_url.get(s["url"], "TIMEOUT")
                if st == "ALIVE":
                    s["verified"] = True
                    verified_hls.append(s)
                elif st in ("MAYBE_GEO", "TIMEOUT") and not p.get("strict_alive_hls_only"):
                    s["verified"] = False
                    maybe_geo_hls.append(s)

            def _prio_stream_key(st_obj: Dict[str, Any]) -> Tuple[int, int, int]:
                u_l = (st_obj.get("url") or "").lower()
                src_l = (st_obj.get("source") or "").lower()
                pref_rank = 0
                if pref_url_pats:
                    pref_rank = next((idx for idx, pat in enumerate(pref_url_pats) if pat in u_l), len(pref_url_pats))
                src_rank = 0 if ("tdt" in src_l or "m3upt" in src_l or "free-tv" in src_l or "official" in src_l) else (1 if "fallback" in src_l else 2)
                alive_rank = 0 if st_obj.get("verified") else 1
                return (pref_rank, alive_rank, src_rank)

            verified_hls.sort(key=_prio_stream_key)
            maybe_geo_hls.sort(key=_prio_stream_key)

        all_hls_ordered = sorted(
            verified_hls + maybe_geo_hls,
            key=lambda st_obj: (
                next((idx for idx, pat in enumerate(pref_url_pats) if pat in (st_obj.get("url") or "").lower()), len(pref_url_pats)) if pref_url_pats else 0,
                0 if st_obj.get("verified") else 1,
                0 if any(k in (st_obj.get("source") or "").lower() for k in ("tdt", "m3upt", "free-tv", "official")) else 1,
            ),
        )
        if all_hls_ordered:
            ordered_streams = all_hls_ordered + all_yt
        else:
            live_yt = [s for s in all_yt if s.get("verified")]
            other_yt = [s for s in all_yt if not s.get("verified")]
            ordered_streams = live_yt + other_yt

        final_channels.append({
            "id": p["id"],
            "rank": p["rank"],
            "country": country,
            "required_vpn": p.get("required_vpn"),
            "name": clean_display_name(p["name"]),
            "short_code": p.get("short_code") or make_short_code(p["name"]),
            "category": p["category"],
            "region": p["region"],
            "epg_id": found_epg,
            "logo": found_logo,
            "web_player": resolved_web_player,
            "replay_url": p.get("replay_url", ""),
            "works_in_france": p.get("works_in_france", True),
            "geo_es": not p.get("works_in_france", True),
            "streams": ordered_streams,
            "youtube": yt_info,
            "is_priority": True,
        })

    # Déblocage ILLIMITÉ de toutes les chaînes secondaires + vérification parallèle rapide des flux (priorité aux flux ALIVE !)
    extra_candidates: List[Dict[str, Any]] = []
    unique_extra_urls = set()
    for key, item in merged_map.items():
        if key in consumed_keys:
            continue
        item["streams"] = dedupe_streams([s for s in item["streams"] if not is_known_dead_url(s.get("url", ""))])
        if not item["streams"] and not item["web_player"]:
            continue
        for s in item["streams"]:
            if s.get("format") in ("hls", "dash") and s.get("url"):
                unique_extra_urls.add(s["url"])
        extra_candidates.append(item)

    print(f"[EXTRA] Vérification parallèle de {len(unique_extra_urls)} flux uniques sur {len(extra_candidates)} chaînes...")
    url_status_cache: Dict[str, str] = {}
    if unique_extra_urls:
        with ThreadPoolExecutor(max_workers=24) as pool:
            futures = {pool.submit(check_hls_status, u, 4): u for u in unique_extra_urls}
            for fut in as_completed(futures):
                u = futures[fut]
                try:
                    url_status_cache[u] = fut.result()
                except Exception:
                    url_status_cache[u] = "TIMEOUT"

    extra_alive_count = 0
    extra_geo_web_count = 0
    extra_dropped_dead = 0
    for item in extra_candidates:
        alive_s: List[Dict[str, Any]] = []
        maybe_geo_s: List[Dict[str, Any]] = []
        yt_s: List[Dict[str, Any]] = []
        for s in item["streams"]:
            fmt = s.get("format")
            if fmt == "youtube":
                yt_s.append(s)
            elif fmt in ("hls", "dash"):
                st = url_status_cache.get(s.get("url", ""), "DEAD")
                if st == "ALIVE":
                    s_ok = dict(s)
                    s_ok["verified"] = True
                    alive_s.append(s_ok)
                elif st == "MAYBE_GEO":
                    s_geo = dict(s)
                    s_geo["verified"] = False
                    maybe_geo_s.append(s_geo)
                # DEAD / TIMEOUT : supprimé automatiquement pour ne garder que des flux fiables !

        ordered_extra_streams = alive_s + yt_s + maybe_geo_s
        if not ordered_extra_streams:
            extra_dropped_dead += 1
            continue

        item["streams"] = ordered_extra_streams
        if alive_s:
            extra_alive_count += 1
        else:
            extra_geo_web_count += 1
        final_channels.append(item)

    print(
        f"[EXTRA] Résultat : {extra_alive_count} chaînes ALIVE (200 OK) | "
        f"{extra_geo_web_count} GEO/YT/Web | {extra_dropped_dead} chaînes mortes supprimées"
    )

    def _stream_health_rank(ch: Dict[str, Any]) -> int:
        streams = ch.get("streams") or []
        if any(s.get("verified") and s.get("format") in ("hls", "dash") for s in streams):
            return 0  # Flux HLS/DASH vérifié fonctionnel (200 OK) en PREMIER !
        if any(s.get("format") == "youtube" for s in streams):
            return 1  # YouTube Live ensuite
        if streams:
            return 2  # Flux MAYBE_GEO (403 depuis US, potentiellement OK en EU/VPN)
        return 3      # Page web uniquement en dernier

    harvest_web_mirrors_for_channels(final_channels)

    country_order = {"ES": 0, "PT": 1, "FR": 2, "SPORT": 3}
    final_channels.sort(
        key=lambda c: (
            0 if c["is_priority"] else 1,
            c["rank"],
            country_order.get(c["country"], 9),
            _stream_health_rank(c),
            0 if c["works_in_france"] else 1,
            normalize(c["name"]),
        )
    )

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    counts = {
        "total_channels": len(final_channels),
        "verified_live_channels": sum(1 for c in final_channels if _stream_health_rank(c) == 0),
        "works_in_france": sum(1 for c in final_channels if c["works_in_france"]),
        "es": sum(1 for c in final_channels if c["country"] == "ES"),
        "pt": sum(1 for c in final_channels if c["country"] == "PT"),
        "fr": sum(1 for c in final_channels if c["country"] == "FR"),
        "sport": sum(1 for c in final_channels if c["country"] == "SPORT"),
    }

    replay_bundle = fetch_all_native_replays()
    replay_videos = replay_bundle["videos"]
    foot_hl_items = build_foot_highlights_feed()
    (DATA_DIR / "foot_highlights.json").write_text(
        json.dumps({"updated_at": now_iso, "items": foot_hl_items}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[FOOT-HIGHLIGHTS] {len(foot_hl_items)} résumés foot français exportés dans foot_highlights.json !")

    (DATA_DIR / "replays_feed.json").write_text(
        json.dumps(
            {
                "updated_at": now_iso,
                "videos": replay_videos,
                "sources": replay_bundle["resolved_sources"],
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    upcoming_matches = fetch_upcoming_sports_matches({c["id"]: c for c in final_channels}, days_ahead=7)
    (DATA_DIR / "sports_schedule.json").write_text(
        json.dumps({"updated_at": now_iso, "matches": upcoming_matches}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    catalog = {
        "app": "BurraTV",
        "version": "17.4.1",
        "updated_at": now_iso,
        "epg_url": EPG_URLS["ES"],
        "epg_urls": EPG_URLS,
        "stats": counts,
        "replays": replays,
        "replay_videos": replay_videos,
        "upcoming_matches": upcoming_matches,
        "channels": final_channels,
    }

    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2)
    (DATA_DIR / "burratv_catalog.json").write_text(catalog_text, encoding="utf-8")

    if (ROOT / "android" / "app" / "src" / "main").exists():
        ANDROID_FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        fb = dict(catalog)
        fb["channels"] = [c for c in final_channels if c["is_priority"]][:70]
        ANDROID_FALLBACK.write_text(json.dumps(fb, ensure_ascii=False, indent=2), encoding="utf-8")

    # Fusionner aussi les chaînes personnalisées de docs/data/user_sync.json dans le M3U (TiviMate / Kodi)
    sync_file = DATA_DIR / "user_sync.json"
    m3u_channels = list(final_channels)
    if sync_file.exists():
        try:
            sync_data = json.loads(sync_file.read_text(encoding="utf-8"))
            hidden = set(sync_data.get("hidden_ids", []))
            overrides = sync_data.get("channel_overrides", {})
            custom_list = sync_data.get("custom_channels", [])
            merged_m3u = []
            for ch in m3u_channels:
                if ch["id"] in hidden:
                    continue
                ov = overrides.get(ch["id"])
                if ov:
                    ch = dict(ch)
                    for k in ("name", "logo", "epg_id", "country", "region", "web_player", "replay_url", "required_vpn"):
                        if ov.get(k):
                            ch[k] = ov[k]
                    if ov.get("streams"):
                        ch["streams"] = ov["streams"]
                merged_m3u.append(ch)
            existing_ids = {c["id"] for c in merged_m3u}
            for cc in custom_list:
                if cc.get("id") and cc["id"] not in existing_ids:
                    merged_m3u.insert(0, cc)
            m3u_channels = merged_m3u
        except Exception as e:
            print(f"[Sync] Ignore user_sync.json error: {e}")

    m3u_lines = [f'#EXTM3U x-tvg-url="{EPG_URLS["ES"]},{EPG_URLS["PT"]},{EPG_URLS["FR"]}"']
    for ch in m3u_channels:
        hls_best = next((s["url"] for s in ch["streams"] if s["format"] in ("hls", "dash")), None)
        if not hls_best:
            continue
        vpn_tag = f" [VPN {ch['required_vpn']}]" if ch.get("required_vpn") else ""
        group = ch["category"].replace('"', "")
        name_clean = (ch["name"] + vpn_tag).replace(",", " ")
        m3u_lines.append(
            f'#EXTINF:-1 tvg-id="{ch["epg_id"]}" tvg-name="{name_clean}" '
            f'tvg-logo="{ch["logo"]}" group-title="{group}",{name_clean}'
        )
        m3u_lines.append(hls_best)

    (DOCS_DIR / "burratv.m3u").write_text("\n".join(m3u_lines) + "\n", encoding="utf-8")
    print(f"[OK] BurraTV v3.0 généré : {counts}")


if __name__ == "__main__":
    build()
