# 🫏📺 BurraTV v13.1 — Édition Ultime (Android TV · Smartphone · Web PWA · Tesla 15" · M3U8)

**BurraTV v13.1** est une suite TV complète pensée autour d'une interface OLED sombre à accents rouge racing (**style BurraMusic**), compatible **Android TV** (Sony Bravia, Hisense, Mi Box, Google TV), **Smartphone Android** (tactile, PiP & Chromecast), **Navigateur Web / PWA**, **Écran 15" Tesla** et **lecteurs M3U8** (TiviMate, Kodi, VLC).

Elle réunit la télévision en direct (Espagne, Portugal, France, Sport européen & NHL), un résolveur de flux HLS en temps réel côté appareil, un Guide EPG avec rappels, des Replays natifs et téléchargeables hors ligne, **YouTube sans pub**, un gestionnaire de **24 comptes diffuseurs**, un **Auto-VPN WireGuard/FastestVPN**, ainsi qu'une **architecture complète de traduction et doublage vocal IA — en ligne comme 100 % hors ligne** (Gemini 4 Live Translate, Gemini 3.8 Studio TTS, ML Kit, Piper UPMC/Siwis/Tom, Kokoro 82M v1.0 et Whisper/Zipformer ASR).

---

## 🔗 Liens permanents (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **📥 APK Universel (Android TV + Smartphone)** | `https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk` |
| **🚗 Mode Tesla 15" (Multi-Vue + Replays + YT)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (mode Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **☁️ Sync Cloud (chaînes perso, ordre & favoris)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |

---

## 📑 Table des matières

1. [Vue d'ensemble et nouveautés de la v13.1 Édition Ultime](#1-vue-densemble-et-nouveautés-de-la-v131-édition-ultime)
2. [Guide complet des touches télécommande Android TV (Rouge · Verte · Jaune · Bleue)](#2-guide-complet-des-touches-télécommande-android-tv-rouge--verte--jaune--bleue)
3. [Commandes tactiles Smartphone, Picture-in-Picture (PiP) & Chromecast](#3-commandes-tactiles-smartphone-picture-in-picture-pip--chromecast)
4. [Traduction & Doublage Vocal IA (En ligne, Anti-429 & 100 % Hors Ligne)](#4-traduction--doublage-vocal-ia-en-ligne-anti-429--100--hors-ligne)
5. [Chaînes en direct, Résolveur Temps Réel & Multi-Vue 2 chaînes](#5-chaînes-en-direct-résolveur-temps-réel--multi-vue-2-chaînes)
6. [Guide TV (EPG), Replays Natifs & Téléchargement Hors Ligne](#6-guide-tv-epg-replays-natifs--téléchargement-hors-ligne)
7. [YouTube Sans Pub + SponsorBlock & 24 Comptes Diffuseurs](#7-youtube-sans-pub--sponsorblock--24-comptes-diffuseurs)
8. [Mode Simple (Maman), Commande Vocale TV & Favoris Persistants](#8-mode-simple-maman-commande-vocale-tv--favoris-persistants)
9. [Auto-VPN (FastestVPN / WireGuard), Sync GitHub & Mode Tesla 15"](#9-auto-vpn-fastestvpn--wireguard-sync-github--mode-tesla-15)
10. [Déploiement sur GitHub, Compilation Automatique & Auto-Update](#10-déploiement-sur-github-compilation-automatique--auto-update)

---

## 1. Vue d'ensemble et nouveautés de la v13.1 Édition Ultime

* **🗣️ Voix hors ligne nettement plus naturelles (`SherpaOfflineEngine.kt`) :**
  * **Vrai Kokoro 82M Multi-Langues v1.0** (`FR`, `PT`, `ES`, `EN`, etc.) avec sélection automatique du phonémiseur natif par langue (`lang`) et des locuteurs exacts (`ff_siwis`, `pf_dora`, `ef_dora`, `af_heart`).
  * **Nouvelles voix Studio françaises UPMC :** **`🇫🇷 Jessica`** *(chaleureuse)* et **`🇫🇷 Pierre`** *(homme naturel)* partageant un seul téléchargement de ~63 Mo, en plus de **Siwis**, **Tom**, **Tugão (PT)**, **DaveFX (ES)** et **Lessac (EN)**.
  * **Traitement prosodique + DSP anti-métallique :** conversion des sous-titres tout en majuscules en casse naturelle, ponctuation finale forcée, suppression de l'offset DC, lissage douceur haute fréquence et fondu cosinus 12 ms début/fin.
* **🎙️ Moteur ASR hors ligne intégré :** télécharge en 1 clic **`Whisper Tiny`** (~75 Mo, 99 langues), **`Zipformer EN Sport`** (~65 Mo, ultra-rapide) ou **`Whisper Base`** (~145 Mo) pour traduire même les chaînes sans sous-titres `CC` (comme FIFA+) en **100 % hors ligne, 0 quota et 0 HTTP 429**.
* **📱 Interface mobile totalement corrigée (`BurraApp.kt` & `TripleEnginePlayer.kt`) :**
  * **Drapeau de langue (`🇫🇷` / `🇵🇹` / `🇪🇸`) toujours visible** en haut à droite (épinglé avec Réglages, barre d'outils centrale en `LazyRow` fluide).
  * **1 appui n'importe où sur la vidéo** réaffiche ou masque immédiatement tous les contrôles (`Play/Pause`, `PiP`, `Cast`, `Trad IA`, `CC`, `Préc./Suiv.`).
  * **PiP + Auto-PiP** (sur touche Accueil) et **Chromecast** (Auto-Cast immédiat dès choix de la TV) directement accessibles depuis l'écran vidéo.
* **📺 Déblocage total sur Sony & Hisense Android TV :** décodage audio PCM forcé (`AudioCapabilities.DEFAULT_AUDIO_CAPABILITIES`) pour que la traduction en direct fonctionne aussi vite sur TV que sur smartphone, et sous-titres `CC` forcés par `TrackSelectionOverride` sur 100 % des flux HLS.

---

## 2. Guide complet des touches télécommande Android TV (Rouge · Verte · Jaune · Bleue)

### 🎨 Touches de Couleurs (accès direct 1 clic)

| Touche couleur | 🏠 Écran Accueil / Grille | 📺 Lecteur Vidéo (OSD masqué) | 🎛️ Lecteur Vidéo (OSD affiché) |
| :--- | :--- | :--- | :--- |
| **🔴 ROUGE** | Bascule **Favoris ↔ Toutes les chaînes** | **Ajouter / Retirer des Favoris** (chaîne en cours) | **Ajouter / Retirer des Favoris** (chaîne en cours) |
| **🟢 VERTE** | Ouvre le **Sélecteur Auto-VPN rapide** | Ouvre le panneau **Trad IA** (doublage, voix, packs) | Ouvre le panneau **Trad IA** (doublage, voix, packs) |
| **🟡 JAUNE** | Bascule **Mode Simple (Maman) ↔ Mode Complet** | **Changer de source** (`Live #1` → `HLS` → `YT` → `Web`) | **Changer de source** (`Live #1` → `HLS` → `YT` → `Web`) |
| **🔵 BLEUE** | Ouvre **YouTube TV Sans Pub** | Ouvre l'**Assistant IA BurraTV** | Ouvre l'**Assistant IA BurraTV** |

### 🎮 Pavé directionnel, Zapping & Touches système

| Touche télécommande | 🏠 Écran Accueil / Grille | 📺 Lecteur Vidéo (OSD masqué) | 🎛️ Lecteur Vidéo (OSD affiché) |
| :--- | :--- | :--- | :--- |
| **▲ Haut / ▼ Bas** | Naviguer dans la grille de chaînes | **Zapper** chaîne suivante / précédente | Naviguer entre la barre haute et le dock bas |
| **◀ Gauche / ▶ Droite** | Naviguer dans la grille / onglets | **Afficher l'OSD** et donner le focus | Naviguer sur **tous** les boutons (Trad IA, CC, VPN, Source, Multi-Vue, Replay…) |
| **CH+ / CH-** *(ou Page+/Page-)* | Faire défiler les chaînes | **Zapper** chaîne suivante / précédente | **Zapper** chaîne suivante / précédente |
| **OK / Centre / Entrée** | Lancer la chaîne sélectionnée | **Afficher l'OSD** + focus sur le dock | Valider le bouton sélectionné |
| **MENU** | — | **Afficher l'OSD** | **Masquer / Afficher l'OSD** |
| **0 à 9 (Pavé numérique)** | Zapping direct par numéro de chaîne | Zapping direct par numéro de chaîne | Zapping direct par numéro de chaîne |
| **BACK (Retour)** | Revenir à l'onglet précédent / fermer dialog | Quitter le lecteur en revenant sur la **même chaîne** | Masquer l'OSD ou quitter vers la **même chaîne** |

---

## 3. Commandes tactiles Smartphone, Picture-in-Picture (PiP) & Chromecast

* **Afficher / Masquer le menu vidéo :** tape **1 fois n'importe où sur la vidéo** (sur les sources Web/YouTube, tape sur la bande supérieure de l'écran). Le menu disparaît automatiquement après 14 s d'inactivité (sauf si tu appuies sur l'épingle **Épingler OSD**).
* **Play / Pause central :** bouton circulaire au centre de l'écran lorsque le menu est affiché sur un flux HLS/DASH.
* **Picture-in-Picture (PiP) :** appuie sur le bouton **`PiP`** directement sous le titre de la chaîne, ou appuie simplement sur la **touche Accueil** de ton téléphone pour passer automatiquement en fenêtre flottante 16:9 (**Auto-PiP**).
* **Chromecast intégré :** appuie sur le bouton **`Cast`** directement sur l'écran vidéo (ou dans la barre d'accueil), choisis ta TV Sony/Hisense/Chromecast — BurraTV lance automatiquement le flux HLS en cours sur la TV (**Auto-Cast**).
* **Verrouillage tactile :** disponible dans le dock inférieur pour éviter les appuis accidentels dans la poche ou en regardant un match.
* **Changement de langue de l'interface (`🇫🇷` / `🇵🇹` / `🇪🇸`) :** drapeau épinglé en permanence en haut à droite de l'écran d'accueil.

---

## 4. Traduction & Doublage Vocal IA (En ligne, Anti-429 & 100 % Hors Ligne)

Ouvre le panneau **Trad IA** (bouton **Trad IA** dans le dock ou touche **🟢 VERTE** sur TV) pour choisir ton mode, ta voix et tes packs hors ligne :

### Modes de traduction disponibles

| Mode | Fonctionnement | Internet / Clé API | Idéal pour |
| :--- | :--- | :--- | :--- |
| **🔴 Live Simultané** | WebSocket **`gemini-4-live-translate`** (trames 100 ms, clonage vocal TV **`🎭 Cloner la voix TV`**, reconnexion auto 60 min) + secours `gemini-live-1` | Clé gratuite Gemini | Matchs en direct, interviews, émissions sans `CC` avec la voix la plus humaine |
| **✨ Auto (Studio IA + CC)** | Combine **Audio IA** (détection Smart VAD 380 ms + recouvrement 350 ms + mémoire de contexte) avec protection **Anti-429** et **Sous-titres CC** | Clé Gemini *(ou sans compte via `CC`)* | Usage polyvalent quotidien sur toutes les chaînes |
| **📦 100% Hors ligne (ASR + Piper)** | **Whisper Tiny / Base** ou **Zipformer EN** (écoute locale) → **Pack ML Kit** (~15 ms) → **Voix Piper / Kokoro** | **0 internet · 0 quota · 0 HTTP 429** | Traduction illimitée sans jamais toucher au quota, même sur FIFA+ sans `CC` |
| **🎙️ Audio IA (Studio)** | Force l'écoute directe de l'audio TV par blocs (2s / 3s / 5s / 8s) avec rotation Anti-429 multi-modèles | Clé gratuite Gemini | Chaînes sans sous-titres `CC` |
| **💬 Sous-titres (CC)** | Traduit les sous-titres `CC` via **Pack ML Kit hors ligne** (<15 ms) puis cascade gratuite 3 niveaux (`Google gtx` → `clients5` → `MyMemory`) | **Aucun compte** | Chaînes avec `CC` (ex. NHL Network), zéro quota |

### Voix disponibles (Profils dans **Trad IA**)

* **`🗣️ Piper / Kokoro (Local)` :** voix neuronales intégrées téléchargeables en 1 clic (`🇫🇷 Jessica`, `🇫🇷 Pierre`, `✨ Kokoro v1.0`, `🇫🇷 Siwis`, `🇫🇷 Tom`, `🇵🇹 Tugão`, `🇪🇸 DaveFX`, `🇬🇧 Lessac`) avec filtre DSP anti-métallique.
* **`🎙️ Gemini Studio` :** voix humaines 24 kHz (`gemini-3.8-flash-lite-tts` / `gemini-3.8-flash-tts`) avec 5 timbres (`Kore`, `Puck`, `Aoede`, `Fenrir`, `Charon`) et lecture PCM sans coupure de fin de phrase.
* **`✨ Auto Naturelle` :** utilise **Gemini Studio** si clé active → bascule sur **Piper / Kokoro** si installé en cas de 429 → puis **Cloud Gratuit** → puis **Android TTS HD**.
* **`⚡ Android Hors ligne` / `☁️ Cloud Gratuit` / `👩 Femme HD` / `👨 Homme HD`** + réglage du volume TV pendant le doublage (**`0% Muet` · `20% Doux` · `45% Stade`**).

### Protection 🛡️ Anti-429 Multi-Modèles & Scanner de clé (`Réglages`)

* **Rotation automatique sur 8 modèles Gemini 2026 :** `3.5 Flash-Lite`, `3.8 Flash`, `3.1 Flash-Lite`, `3.6 Flash`, `4 Hydrogen`, `3 Flash`, `2.5 Flash-Lite`, `2.5 Flash` (chaque modèle ayant son propre quota gratuit, la capacité effective est multipliée par 6 à 8×).
* **Lissage RPM (4,5 s par modèle)**, lecture automatique de `Retry-After`, secours automatique sur ton ASR hors ligne si tous les modèles sont en pause, et bouton **`🔍 Scanner`** dans Réglages pour détecter en 1 clic les modèles actifs sur ta clé API (`AQ.` ou `AIza`).

---

## 5. Chaînes en direct, Résolveur Temps Réel & Multi-Vue 2 chaînes

* **Triple Moteur de lecture (`TripleEnginePlayer.kt`) :** **ExoPlayer HLS/DASH** (prioritaire, 4K/1080p/720p, auto-reconnect, garde-fou anti-gel 9 s), **YouTube Live natif** et **Lecteur Web officiel avec AdBlock**.
* **Résolveur Direct Temps Réel côté appareil (`LiveStreamResolver.kt`) :** extrait en direct les flux `.m3u8` frais avec ton IP française pour **RTP 1 / 2 / 3 / Internacional / Açores / Madeira**, **Aragón TV**, **Telemadrid INT** et **Andalucía TV** (exclusion stricte de *Canal Sur 2 / Accessible* et logo vert `atv` embarqué).
* **Multi-Vue 2 chaînes simultanées :** regarde 2 matchs côte à côte (paysage/TV) ou l'un au-dessus de l'autre (portrait) avec bascule audio instantanée **Son A ↔ Son B**.
* **Édition complète (`✏️`) & Import M3U :** modifie n'importe quelle chaîne, détecte automatiquement son logo & son Guide EPG (**Auto Logo & Guide EPG**), importe un extrait M3U, ou réinitialise une chaîne en 1 clic (**Réinitialiser cette chaîne**).

---

## 6. Guide TV (EPG), Replays Natifs & Téléchargement Hors Ligne

* **Onglet Guide :** grille horaire complète (*Maintenant*, *Ce soir*, prochains programmes), barre de progression en temps réel et **Rappels de programmes**.
* **Onglet Replay :** hubs dédiés par chaîne/pays (France, Espagne, Portugal, Sport), ouverture dans l'appli officielle ou le navigateur intégré sans pub, et **téléchargement hors ligne** (`OfflineReplayManager.kt`) pour regarder tes replays sans réseau.

---

## 7. YouTube Sans Pub + SponsorBlock & 24 Comptes Diffuseurs

* **Onglet YouTube (`YouTubeTvScreen.kt` & `YouTubeAdFreeEngine.kt`) :** navigation optimisée télécommande TV et mobile, **blocage intégré des publicités YouTube**, saut automatique des segments sponsorisés (**SponsorBlock**) et session isolée.
* **24 Comptes Diffuseurs (`BroadcasterAccountsManager.kt`) :** icône **Clé** en haut — stocke localement tes identifiants gratuits (TF1+, M6+, France.tv, Arte, RTVE Play, Atresplayer, Canal Sur Más, RTP Play, Opto SIC, TVI Player, RTS, RTBF Auvio, DAZN…) pour une connexion rapide dans le lecteur Web.

---

## 8. Mode Simple (Maman), Commande Vocale TV & Favoris Persistants

* **Mode Simple (Maman) :** touche **🟡 JAUNE** (ou `Réglages → Mode Simple`) — grandes cartes épurées, favoris persistants (`commit()` + fusion cloud) toujours en haut, dock lecteur simplifié (`Préc.`, `Suiv.`, `Favori`, `Source`, `Retour`) et retour exact sur la chaîne quittée.
* **Commande Vocale native (`VoiceSearchOverlay.kt`) :** demande `RECORD_AUDIO`, anneau micro animé réactif au volume de la voix, transcription en direct, raccourcis 1-clic (`Extremadura`, `Andalucía`, `RTP 1`, `Sport`, `YouTube`, `Favoris`) et bascule **Clavier TV** immédiate.

---

## 9. Auto-VPN (FastestVPN / WireGuard), Sync GitHub & Mode Tesla 15"

* **Auto-VPN par chaîne (`AutoVpnManager.kt`) :** tunnel **WireGuard natif intégré** (import de profils `.conf` par pays ES/PT/CH/BE/UK/DE/IE/IT) + support FastestVPN/OpenVPN et proxies de secours — s'active automatiquement sur les chaînes géobloquées et se coupe dès que tu reviens sur une chaîne libre en France.
* **Sync Cloud GitHub (`GitHubSyncManager.kt`) :** lecture automatique sans token + synchronisation bi-directionnelle (TV ↔ Mobile ↔ Web ↔ Tesla) de ton ordre personnalisé, tes favoris, tes chaînes perso et tes overrides avec un GitHub PAT.
* **Mode Tesla 15" (`docs/tesla.html`) :** interface tactile dédiée à l'écran central Tesla (Multi-Vue 2 chaînes, Replays, YouTube, Sync GitHub et anti-cache `?t=`).

---

## 10. Déploiement sur GitHub, Compilation Automatique & Auto-Update

1. Dépose **`latest.zip`**, **`README.md`** et **`.github/workflows/build-apk.yml`** sur **`https://github.com/SupperFredo/BurraTV`** *(conserve `debug_keystore.zip` pour garder la même signature d'APK)*.
2. **Automatisations GitHub Actions :**
   * **Job 1 (`Auto-Update Chaînes`) :** tourne automatiquement **toutes les 6 heures** (`0 */6 * * *`), vérifie et met à jour `burratv_catalog.json` et `burratv.m3u`.
   * **Job 2 (`Build APK Universel`) :** détecte automatiquement le numéro de version depuis `latest.zip`, télécharge **`sherpa-onnx.aar`** de manière autonome via Gradle, compile l'APK universel (ARM64 + ARMv7 + x86) et publie la release **Latest**.
3. **Mise à jour en 1 clic sur tes appareils :** ouvre **Réglages → Vérifier mise à jour GitHub** (avec anti-cache `?t=` + `FORCE_NETWORK` et bouton **Vider le cache & forcer rechargement GitHub**).
