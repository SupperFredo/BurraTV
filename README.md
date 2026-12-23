# 🫏📺 BurraTV v9.0 — Suite TV Ultime (Doublage Vocal IA · Replays par Groupe · 24 Comptes Sport & TV · Guide 48h · Auto-VPN · Tesla 15")

**BurraTV v9.0** est une suite TV moderne et épurée pour **Sony Bravia Android TV KD-70XF8305 (70")**, **Smartphone Android (Chromecast & PiP)**, **Web PWA**, **Playlist M3U8** et **Écran 15" Tesla**.

---

## 🔗 Liens permanents (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **📥 APK Universel (Sony TV + Smartphone)** | `https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk` |
| **🚗 Mode Tesla 15" (Multi-Vue + Replays)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **☁️ Sync Cloud (chaînes perso & ordre)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |

---

## 📑 Table des matières

1. [Traduction Vocale IA en Direct (Doublage TTS + Audio ExoPlayer → Gemini 3.8)](#1-traduction-vocale-ia-en-direct-doublage-tts--audio-exoplayer--gemini-38)
2. [Replays Simples par Groupe de Chaînes (TF1+, M6+, france.tv, ES, PT, Sport)](#2-replays-simples-par-groupe-de-chaînes-tf1-m6-francetv-es-pt-sport)
3. [24 Comptes Diffuseurs & Sport (`🔐 Comptes` — beIN, Sport TV PT, Canal+, RTS, RTBF, TF1+, M6+…)](#3-24-comptes-diffuseurs--sport--comptes--bein-sport-tv-pt-canal-rts-rtbf-tf1-m6)
4. [Guide TV 48h Réparé (`🔴 En cours` · `🌙 Ce soir 20h+` · `📅 Demain` + 🔔 Rappels)](#4-guide-tv-48h-réparé--en-cours---ce-soir-20h---demain---rappels)
5. [Bloqueur de pubs auto, Replays Hors Ligne, Multi-Vue 2 Flux & Mode Éco 720p](#5-bloqueur-de-pubs-auto-replays-hors-ligne-multi-vue-2-flux--mode-éco-720p)
6. [Token GitHub (PAT) & Clé gratuite Gemini](#6-token-github-pat--clé-gratuite-gemini)
7. [Auto-VPN 4-en-1 : OpenVPN (FastestVPN), WireGuard, VPN Gratuit & Proxy](#7-auto-vpn-4-en-1--openvpn-fastestvpn-wireguard-vpn-gratuit--proxy)
8. [Déploiement Auto-Release sur GitHub & Installation Sony Bravia KD-70XF8305](#8-déploiement-auto-release-sur-github--installation-sony-bravia-kd-70xf8305)

---

## 1. Traduction Vocale IA en Direct (Doublage TTS + Audio ExoPlayer → Gemini 3.8)

* **Vraie traduction vocale (`LiveVoiceDubber.kt`) :** BurraTV capte l'audio numérique du match directement dans ExoPlayer (`PCM 16-bit` & `PCM Float`, sans micro), le traduit via **Gemini 3.8 Flash** (avec auto-guérison anti-404) et **lit la traduction à voix haute** en baissant automatiquement le volume TV à 22 % pendant la phrase !
* **Bug sportif corrigé :** les mentions « Direct FR / Direct France » ne bloquent plus la traduction auto sur **FIFA+**, **UEFA.tv**, **Red Bull TV**, **BBC**, **ITV**, **ZDF**, **NHL** — tout en continuant à exclure les chaînes réellement francophones, espagnoles et portugaises.
* **Panneau complet `🤖 Trad ⚙` dans le lecteur :** active/coupe la **`🔊 Traduction Vocale (Doublage)`**, les **`💬 Sous-titres traduits`**, teste la voix (**`🔊 Tester voix`**), règle la vitesse (`0.95x / 1.1x / 1.3x`), force la traduction sur la chaîne en cours, ou change la langue cible (`FR / PT / ES / EN`).

---

## 2. Replays Simples par Groupe de Chaînes (TF1+, M6+, france.tv, ES, PT, Sport)

L'onglet **`🎬 Replay`** fonctionne désormais **par groupe de chaînes** (simple et épuré, 22 groupes) :
1. Choisis un univers (`🔥 Tous` · `🇫🇷 France` · `🇪🇸 Espagne` · `🇵🇹 Portugal` · `⚽ Sport` · `💾 Hors ligne`).
2. Clique sur le groupe voulu (**TF1+**, **M6+**, **france.tv** avec son vrai logo réparé, **ARTE.tv**, **Canal Extremadura**, **TV Galicia**, **Canal Sur**, **RTVE Play**, **Atresplayer**, **Mitele**, **RTP Play**, **SIC/OPTO**, **TVI Player**, **Sport TV/Canal 11**, **Foot Européen**, **NHL**, **F1/MotoGP**, **NBA/Tennis**, **UFC/Rugby/Cyclisme**).
3. À l'intérieur du groupe :
   * **Bouton rouge principal :** ouvre tout le catalogue officiel complet de ce groupe (épisodes complets TF1+, M6+, france.tv…) **directement dans BurraTV** avec Widevine DRM, bloqueur de pubs auto et remplissage automatique de ton compte (`🔑`).
   * **Grille vidéo propre :** uniquement les vidéos directes de CE groupe, sans mélange.

---

## 3. 24 Comptes Diffuseurs & Sport (`🔐 Comptes` — beIN, Sport TV PT, Canal+, RTS, RTBF, TF1+, M6+…)

Tous stockés **100 % en local sur ton appareil** (jamais sur GitHub public), avec **Auto-Remplissage (`🔑`)**, cookies persistants et **DRM Widevine** :
* **⚽ Sport (14 comptes) :** **beIN SPORTS France**, **Canal+ / myCANAL**, **Sport TV Portugal**, **DAZN (FR / PT / NHL)**, **RMC Sport**, **Eurosport / Max Sport**, **RTS Play (Suisse FR)**, **RTBF Auvio (Belgique FR)**, **RTL Play (Belgique FR)**, **Movistar Plus+ (ES)**, **Amazon Prime Video**, **UEFA.tv**, **BBC iPlayer / ITVX**, **NHL.com / NHL.tv**.
* **🇫🇷 France :** **TF1+**, **M6+**, **france.tv** (+ Canal+, beIN, RMC, Eurosport).
* **🇪🇸 Espagne :** **RTVE Play**, **Atresplayer**, **Mitele**, **Régionales ES (Sur/TVG/3Cat)** (+ Movistar+).
* **🇵🇹 Portugal :** **RTP Play**, **OPTO / SIC**, **TVI Player** (+ Sport TV Portugal, DAZN PT).

---

## 4. Guide TV 48h Réparé (`🔴 En cours` · `🌙 Ce soir 20h+` · `📅 Demain` + 🔔 Rappels)

* Ajout de **`xmltvfr.fr`** + nettoyage des titres entre parenthèses pour associer beaucoup plus de chaînes au Guide 48h.
* Fini l'écran qui reste figé sur les mêmes cartes `LIVE` en cliquant sur **`🌙 Ce soir`** ou **`📅 Demain`** : si le filtre actuel (ex. `⚽ Foot`) n'a pas de grille XMLTV future, un écran clair avec un bouton **`📺 Voir tout le programme Ce soir / Demain (FR · ES · PT)`** bascule en 1 clic vers tous les programmes disponibles.

---

## 5. Bloqueur de pubs auto, Replays Hors Ligne, Multi-Vue 2 Flux & Mode Éco 720p

Bloqueur de pubs désactivable en 1 clic (`🚫 Pubs ON/OFF`), sauvegarde hors ligne MP4/HLS, **Multi-Vue 2 chaînes** (Sony TV, Smartphone & Tesla 15" avec `🔊 Son A/B`), OSD 14s + `📌`, Mode Éco 720p, PiP, Voix FR/PT/ES et drapeau langue en haut à droite.

---

## 6. Token GitHub (PAT) & Clé gratuite Gemini

* **PAT GitHub (Sync Cloud)** : *github.com → Settings → Developer settings → Fine-grained tokens* → **`SupperFredo/BurraTV`** → **Contents : Read and write** → colle dans `⚙️ → ☁️ Sync GitHub`.
* **Clé Gemini (requise pour la Traduction Vocale IA)** : *aistudio.google.com/apikey* → colle dans `⚙️ Réglages → Clé API Gemini` puis clique **`🧪 Tester IA`**.

---

## 7. Auto-VPN 4-en-1 : OpenVPN (FastestVPN), WireGuard, VPN Gratuit & Proxy

Menu **`🛡️ VPN`** : WireGuard natif, OpenVPN FastestVPN, Proxy SOCKS5 FastestVPN et VPN Gratuit (Proxy Auto + VPN Gate), avec **Auto-OFF automatique** sur Direct FR ou au retour.

---

## 8. Déploiement Auto-Release sur GitHub & Installation Sony Bravia KD-70XF8305

Remplace **`latest.zip`**, **`README.md`** et **`.github/workflows/build-apk.yml`** sur **`https://github.com/SupperFredo/BurraTV`** (garde **`debug_keystore.zip`**). Téléchargement Sony TV (Downloader) :
`https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk`
