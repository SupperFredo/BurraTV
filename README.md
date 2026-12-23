# 🫏📺 BurraTV v8.3 — Suite TV Ultime (Traduction Audio IA Directe Gemini 3.8 · Panneau Traduction · Guide 48h · Comptes DRM · Tesla 15")

**BurraTV v8.3** intègre une **vraie traduction audio en direct sans micro** (capture directe du flux audio numérique dans ExoPlayer → **Gemini 3.8 Flash**), un **panneau complet de réglages de traduction**, le **Guide TV 48h + Rappels**, **15 groupes de Comptes Diffuseurs avec DRM Widevine**, **67 sources Replays Natifs**, **Bloqueur de pubs**, **Replays Hors Ligne**, **Multi-Vue 2 Flux**, **Auto-VPN 4-en-1** et **Mode Tesla 15"**.

---

## 🔗 Liens permanents (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **📥 APK Universel (Sony TV + Smartphone)** | `https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk` |
| **🚗 Mode Tesla 15" (Multi-Vue + Replays Natifs)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **☁️ Sync Cloud (chaînes perso & ordre)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |

---

## 📑 Table des matières

1. [Nouveautés v8.3 : Traduction Audio IA Directe (Sans Micro) & Panneau de Réglages](#1-nouveautés-v83--traduction-audio-ia-directe-sans-micro--panneau-de-réglages)
2. [Guide TV complet sur 48h (Ce soir, Demain, Grille déroulable & 🔔 Rappels)](#2-guide-tv-complet-sur-48h-ce-soir-demain-grille-déroulable---rappels)
3. [Gestionnaire de Comptes Diffuseurs (`🔐 Comptes`) & DRM Widevine](#3-gestionnaire-de-comptes-diffuseurs--comptes--drm-widevine)
4. [67 Sources Replays 100 % Intégrés In-App (TV FR/ES/PT + ARTE VOD + Tous Sports)](#4-67-sources-replays-100--intégrés-in-app-tv-frespt--arte-vod--tous-sports)
5. [Bloqueur de pubs auto, Replays Hors Ligne, Multi-Vue 2 Flux & Mode Éco 720p](#5-bloqueur-de-pubs-auto-replays-hors-ligne-multi-vue-2-flux--mode-éco-720p)
6. [Token GitHub (PAT) & Clé gratuite Gemini](#6-token-github-pat--clé-gratuite-gemini)
7. [Auto-VPN 4-en-1 : OpenVPN (FastestVPN), WireGuard, VPN Gratuit & Proxy](#7-auto-vpn-4-en-1--openvpn-fastestvpn-wireguard-vpn-gratuit--proxy)
8. [Déploiement Auto-Release sur GitHub & Installation Sony Bravia KD-70XF8305](#8-déploiement-auto-release-sur-github--installation-sony-bravia-kd-70xf8305)

---

## 1. Nouveautés v8.3 : Traduction Audio IA Directe (Sans Micro) & Panneau de Réglages

### Pourquoi la traduction ne s'affichait pas sur FIFA+ avant la v8.3
95 % des chaînes sportives en direct (dont **FIFA+**) ne contiennent **aucune piste de sous-titres (CC)** dans le flux HLS. L'ancien traducteur attendait des sous-titres qui n'existaient pas.

### La solution v8.3 (`LiveAudioTapProcessor.kt` + `Gemini 3.8 Flash`)
* **Capture audio numérique directe dans ExoPlayer :** BurraTV intercepte directement le flux PCM décodé (16 kHz mono WAV, **zéro permission micro**, zéro bruit ambiant, fonctionne avec écouteurs Bluetooth et sur ta Sony Bravia 70"), filtre les silences et envoie les commentaires en direct à **Gemini 3.8 Flash** (avec auto-guérison anti-404) pour afficher la traduction en sous-titres au bas de l'écran.
* **Panneau de réglages en appuyant sur `🤖 Trad ⚙` dans le lecteur :**
  * **Diagnostic temps réel** (affiche `🔊 Audio direct (48 kHz) → Gemini 3.8 Flash`, ou t'indique immédiatement si la clé API Gemini manque).
  * **ON / OFF global** + **Forcer sur cette chaîne**.
  * **Mode :** `✨ Auto (Audio IA + CC)` · `🎙️ Audio IA (Gemini)` · `💬 Sous-titres (CC)`.
  * **Langue cible :** `Auto` · `🇫🇷 FR` · `🇵🇹 PT` · `🇪🇸 ES` · `🇬🇧 EN`.
  * **Exclusions auto :** `🇪🇸 Espagnol`, `🇵🇹 Portugais`, `🇫🇷 Français` (toutes 3 exclues par défaut).
  * **Cadence Audio IA :** `4s` / `6s` / `10s` + **Taille des sous-titres** (`S` / `M` / `L`).

---

## 2. Guide TV complet sur 48h (Ce soir, Demain, Grille déroulable & 🔔 Rappels)

3 créneaux (`🔴 En cours`, `🌙 Ce soir 20h+`, `📅 Demain`), jusqu'à **30 émissions à venir** par chaîne avec descriptions et bouton **`🔔`** pour déclencher une alerte **`▶ Voir`** à l'heure exacte.

---

## 3. Gestionnaire de Comptes Diffuseurs (`🔐 Comptes`) & DRM Widevine

Enregistre en local tes identifiants pour **15 groupes** (**TF1+, M6+, france.tv, Canal+, RTVE Play, Atresplayer, Mitele, Régionales ES, RTP Play, OPTO/SIC, TVI Player, DAZN, UEFA.tv, RTBF/RTS, BBC/ITV**) : **Auto-Remplissage (`🔑`)**, cookies persistants et **DRM Widevine EME** activés dans l'app.

---

## 4. 67 Sources Replays 100 % Intégrés In-App (TV FR/ES/PT + ARTE VOD + Tous Sports)

18 sources **France** (+ ARTE.tv VOD complets MP4/HLS), 13 **Espagne**, 10 **Portugal** et 26 **Tous Sports** (LDC, Europa, Liga Portugal, Premier League, LaLiga, Serie A, Bundesliga, Ligue 1, NHL, F1, MotoGP, NBA, Tennis, UFC, Rugby, Cyclisme).

---

## 5. Bloqueur de pubs auto, Replays Hors Ligne, Multi-Vue 2 Flux & Mode Éco 720p

Bloqueur de pubs désactivable en 1 clic (`🚫 Pubs ON/OFF`), sauvegarde hors ligne MP4/HLS, **Multi-Vue 2 chaînes** (Sony TV, Smartphone & Tesla 15" avec `🔊 Son A/B`), OSD 14s + `📌`, Mode Éco 720p, PiP, Voix FR/PT/ES et drapeau langue en haut à droite.

---

## 6. Token GitHub (PAT) & Clé gratuite Gemini

* **PAT GitHub (Sync Cloud)** : *github.com → Settings → Developer settings → Fine-grained tokens* → **`SupperFredo/BurraTV`** → **Contents : Read and write** → colle dans `⚙️ → ☁️ Sync GitHub`.
* **Clé Gemini (requise pour la Traduction Audio IA)** : *aistudio.google.com/apikey* → colle dans `⚙️ Réglages → Clé API Gemini` puis clique **`🧪 Tester IA`**.

---

## 7. Auto-VPN 4-en-1 : OpenVPN (FastestVPN), WireGuard, VPN Gratuit & Proxy

Menu **`🛡️ VPN`** : WireGuard natif, OpenVPN FastestVPN, Proxy SOCKS5 FastestVPN et VPN Gratuit (Proxy Auto + VPN Gate), avec **Auto-OFF automatique** sur Direct FR ou au retour.

---

## 8. Déploiement Auto-Release sur GitHub & Installation Sony Bravia KD-70XF8305

Remplace **`latest.zip`**, **`README.md`** et **`.github/workflows/build-apk.yml`** sur **`https://github.com/SupperFredo/BurraTV`** (garde **`debug_keystore.zip`**). Téléchargement Sony TV (Downloader) :
`https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk`
