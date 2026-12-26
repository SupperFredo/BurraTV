<p align="center">
  <img src="docs/icon.svg" width="112" alt="Logo BurraTV" />
</p>

<h1 align="center">BurraTV v13.12 — Double Édition (Ultime & Light)</h1>

<p align="center">
  <strong>Android TV (Sony · Hisense · Mi Box · Google TV) · Smartphone Android · Web PWA · Tesla 15" · M3U8</strong><br/>
  Interface OLED sombre à accents rouge racing · Direct · Guide EPG · Replays Hors Ligne · YouTube Sans Pub · Auto-VPN · Traduction & Doublage IA
</p>

---

## 📥 Téléchargements directs (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **🔥 APK Édition Ultime (Complet + Packs hors ligne)** | [`BurraTV-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk) |
| **⚡ APK Édition Light (Ultra-léger · Idéal TV Hisense / Mi Box)** | [`BurraTV-light-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-light-latest.apk) |
| **🚗 Mode Tesla 15" (Multi-Vue + Replays + YouTube)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (Mode Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **☁️ Sync Cloud (chaînes perso, ordre & favoris)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |
| **🩺 Dernier Dump Diagnostic TV → GitHub** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/last_dump.txt` |

---

## 📦 Comparatif : Édition Ultime vs Édition Light

Les deux éditions partagent exactement la **même signature (`debug.keystore`)** : tu peux passer de l'une à l'autre sur n'importe quel appareil sans perdre tes favoris, ta clé Gemini ni tes réglages. Une fois installée, la mise à jour directe dans l'appli reste automatiquement sur l'édition choisie.

| Fonctionnalité | 🔥 **Édition Ultime** (`BurraTV-latest.apk`) | ⚡ **Édition Light** (`BurraTV-light-latest.apk`) |
| :--- | :---: | :---: |
| **Poids APK (ARM32 + ARM64 compressé)** | **~45–55 Mo** | **~16–22 Mo** *(ultra-léger)* |
| **Appareils recommandés** | Smartphones puissants & TV récentes (Sony) | **TV Hisense, Mi Box 3** & mobiles légers |
| **Direct, Guide EPG, Replays Natifs/Hors ligne, Multi-Vue 2 chaînes** | ✅ | ✅ |
| **YouTube Sans Pub + SponsorBlock, 24 Comptes Diffuseurs, Mode Maman** | ✅ | ✅ |
| **Tactile Mobile, Mini-Lecteur PiP dans l'app, Auto-PiP, Chromecast sur vidéo** | ✅ | ✅ |
| **Audio vocal 48 kHz zéro grésillement + Sous-titres CC natifs (OFF par défaut)** | ✅ | ✅ |
| **Traduction Gemini (Live Simultané + Watchdog 15s, Studio IA Anti-429, Neural Gratuit)** | ✅ | ✅ |
| **🌿 Sous-titres IA seuls sans voix (Éco API) + Pause auto vidéo/inactif** | ✅ | ✅ |
| **Auto-VPN WireGuard/FastestVPN + Sync GitHub (`Chaînes + Dumps` ou `Dumps seuls`)** | ✅ | ✅ |
| **🩺 Dump Logs Diagnostic + Envoi 1-clic TV → GitHub** | ✅ | ✅ |
| **Packs hors ligne intégrés (ML Kit + Voix Piper Jessica/Pierre & Kokoro + ASR Whisper/Zipformer)** | ✅ | ❌ *(exclus pour préserver RAM & stockage)* |

---

## 📑 Table des matières

1. [Nouveautés majeures de la v13.12](#1-nouveautés-majeures-de-la-v1312)
2. [Guide complet des touches télécommande Android TV (Rouge · Verte · Jaune · Bleue)](#2-guide-complet-des-touches-télécommande-android-tv-rouge--verte--jaune--bleue)
3. [Commandes tactiles Smartphone, Mini-Lecteur PiP dans l'App & Chromecast](#3-commandes-tactiles-smartphone-mini-lecteur-pip-dans-lapp--chromecast)
4. [Traduction & Doublage Vocal IA (Live, Éco Sous-titres, Anti-429 & 100 % Hors Ligne)](#4-traduction--doublage-vocal-ia-live-éco-sous-titres-anti-429--100--hors-ligne)
5. [Sous-titres natifs `CC` & Audio vocal 48 kHz sans grésillement](#5-sous-titres-natifs-cc--audio-vocal-48-khz-sans-grésillement)
6. [Chaînes en direct, Résolveur Temps Réel & Multi-Vue 2 chaînes](#6-chaînes-en-direct-résolveur-temps-réel--multi-vue-2-chaînes)
7. [Guide TV (EPG), Replays Natifs & Téléchargement Hors Ligne](#7-guide-tv-epg-replays-natifs--téléchargement-hors-ligne)
8. [YouTube Sans Pub + SponsorBlock & 24 Comptes Diffuseurs](#8-youtube-sans-pub--sponsorblock--24-comptes-diffuseurs)
9. [Mode Simple (Maman), Commande Vocale TV & Favoris Persistants](#9-mode-simple-maman-commande-vocale-tv--favoris-persistants)
10. [Auto-VPN, Sync GitHub (`Chaînes + Dumps` vs `Dumps seuls`), Dump TV & Tesla 15"](#10-auto-vpn-sync-github-chaînes--dumps-vs-dumps-seuls-dump-tv--tesla-15)
11. [Architecture 100 % Autonome (`latest.zip`), Compilation Automatique & Auto-Update](#11-architecture-100--autonome-latestzip-compilation-automatique--auto-update)

---

## 1. Nouveautés majeures de la v13.12

* **🫏 Nouveau Logo Ultra-Moderne & Épuré :** suppression de tous les cercles et doubles bordures — silhouette géométrique d'âne minimaliste blanc & rouge racing (`#E50914`) avec triangle Play intégré, sur fond OLED obsidienne (`docs/icon.svg`, icônes Android `mdpi → xxxhdpi` et nouvelle bannière Android TV `tv_banner.png`).
* **🌿 Mode 1-clic « Sous-titres IA seuls sans voix (Éco API) » :** traduit les chaînes sans piste `CC` (ex. FIFA+) uniquement en sous-titres traduits sans lancer de synthèse vocale TTS ni de WebSocket audio continu — divise fortement la consommation de quota gratuit (et **0 requête API** si Whisper hors ligne est installé sur Ultime). Pause automatique lorsque la vidéo est en pause ou lorsque voix + sous-titres sont éteints, avec compteur de requêtes API en direct.
* **🔑 Contrôle fin du Token GitHub (PAT) :** choisis par appareil dans **⚙️ Réglages → Sync GitHub** entre **`☁️ Chaînes + Dumps`** (synchro complète multi-appareils) et **`🩺 Dumps seuls`** (tes chaînes et favoris restent 100 % locaux, le PAT ne sert qu'à envoyer tes Dumps Logs sur GitHub et vérifier les releases).
* **🔊 Audio vocal 48 kHz sans grésillement ni coupure :** rééchantillonnage natif 48 000 Hz AudioFlinger, fondu cosinus entrée/sortie et 320–380 ms de silence pur avant mise en pause de `AudioTrack` sur Android TV.
* **💬 Sous-titres désactivés par défaut & `CC` natif réparé :** ni `CC` ni `Afficher les sous-titres traduits` ne sont cochés d'office ; l'activation manuelle de `CC` affiche enfin le `SubtitleView` natif ExoPlayer stylisé (WebVTT, CEA-608/708, DVB, Télétexte).
* **🏒 Fix capture audio NHL Network / Dolby AC-3 sur Android TV :** décodage PCM forcé sans `AudioCapabilitiesReceiver` HDMI/ARC + reconnaissance automatique des chaînes sport anglophones (`NHL Network`, `TSN`, `ESPN`, `Sky Sports`…) + garde-fou 15 s sur `Live Simultané`.
* **📦 `latest.zip` 100 % autonome :** un seul transfert de `latest.zip` met désormais automatiquement à jour ce **`README.md`**, le catalogue, les **2 APK (Ultime + Light)** et les **notes de release** sur GitHub.

---

## 2. Guide complet des touches télécommande Android TV (Rouge · Verte · Jaune · Bleue)

### 🎨 Touches de Couleurs (accès direct en 1 clic)

| Touche couleur | 🏠 Écran Accueil / Grille | 📺 Lecteur Vidéo (OSD masqué) | 🎛️ Lecteur Vidéo (OSD affiché) |
| :--- | :--- | :--- | :--- |
| **🔴 ROUGE** | Bascule **Favoris ↔ Toutes les chaînes** | **Ajouter / Retirer des Favoris** (chaîne en cours) | **Ajouter / Retirer des Favoris** (chaîne en cours) |
| **🟢 VERTE** | Ouvre le **Sélecteur Auto-VPN rapide** | Ouvre le panneau **Trad IA** (doublage, éco sous-titres, voix) | Ouvre le panneau **Trad IA** (doublage, éco sous-titres, voix) |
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

## 3. Commandes tactiles Smartphone, Mini-Lecteur PiP dans l'App & Chromecast

* **Afficher / Masquer le menu vidéo :** 1 appui n'importe où sur la vidéo (bande supérieure sur source Web/YouTube).
* **Mini-Lecteur PiP intégré dans l'application :** appuie sur **`Mini`** (ou la flèche **`⌄`** / touche Retour) pour réduire le direct dans une **fenêtre flottante 16:9 déplaçable au doigt** tout en naviguant sur **Direct**, **Guide EPG**, **Replays** et **Réglages** **sans aucun rechargement vidéo**.
* **Picture-in-Picture Système (`PiP Ext` + Auto-PiP) :** appuie sur **`PiP Ext`** ou sur la **touche Accueil** du téléphone pour garder la vidéo en fenêtre flottante au-dessus des autres applis Android.
* **Chromecast intégré :** bouton **`Cast`** directement sur l'écran vidéo — dès que tu sélectionnes ta TV, BurraTV lance le flux HLS automatiquement (**Auto-Cast**).
* **Drapeau de langue (`🇫🇷` / `🇵🇹` / `🇪🇸`) :** épinglé en permanence en haut à droite à côté de **⚙️ Réglages**.

---

## 4. Traduction & Doublage Vocal IA (Live, Éco Sous-titres, Anti-429 & 100 % Hors Ligne)

Ouvre **🤖 Trad IA** (dock du lecteur ou touche **🟢 VERTE** sur TV). L'encadré de diagnostic en haut est épinglé à hauteur fixe (zéro tremblement sur Android TV et mobile).

### Modes de traduction

| Mode | Fonctionnement | Quota / Internet | Idéal pour |
| :--- | :--- | :--- | :--- |
| **🌿 Sous-titres IA seuls (1 clic)** | Coupe la voix (0 TTS), quitte le WebSocket Live audio, affiche uniquement les sous-titres traduits (Studio IA 5s ou Whisper local) | **Économie maximale** *(ou 0 quota avec Whisper sur Ultime)* | Chaînes sans piste `CC` (FIFA+, etc.) quand tu veux lire sans voix |
| **🔴 Live Simultané** | WebSocket **`gemini-4-live-translate`** (trames 100 ms, **`🎭 Cloner la voix TV`**, reconnexion auto 60 min + garde-fou muet 15 s) | Clé gratuite Gemini | Matchs en direct et interviews avec voix ultra-naturelle |
| **✨ Auto (Studio IA + CC)** | Audio IA par blocs (Smart VAD + filtre stade 130 Hz + rotation **🛡️ Anti-429** sur 8 modèles Gemini) + secours `CC` | Clé gratuite Gemini | Usage quotidien polyvalent sur TV et mobile |
| **📦 100 % Hors ligne** *(Ultime)* | **Whisper Base / Tiny** ou **Zipformer EN** (avec choix de la langue parlée + anti-hallucinations) → **Google Neural Gratuit** ou **ML Kit** → **Voix Piper / Kokoro** | **0 quota Gemini · 0 HTTP 429** | Traduction illimitée 24h/24 sur smartphone puissant |
| **💬 Sous-titres (CC)** | Traduit les pistes `CC` via **Google Neural Gratuit** / **ML Kit** | **Aucun compte** | Chaînes avec `CC` intégrés |

### Voix disponibles

* **🗣️ Piper / Kokoro (Local — Édition Ultime) :** moteur **`sherpa-onnx-v1.12.14`** avec voix Studio françaises **`🇫🇷 Jessica`** *(femme)* et **`🇫🇷 Pierre`** *(homme)*, **`✨ Kokoro v1.0`** *(FR/PT/ES/EN)*, **`Siwis`**, **`Tom`**, **`Tugão`**, **`DaveFX`** et **`Lessac`**, nettoyage auto des doublons `.onnx` (~540 Mo économisés) et garde-fou 2 threads sur TV < 3,5 Go RAM.
* **🎙️ Gemini Studio / ✨ Auto Naturelle / Android HD / Cloud Gratuit :** sortie 48 kHz propre + réglage du volume TV pendant le doublage (**`0% Muet` · `20% Doux` · `45% Stade`**).

---

## 5. Sous-titres natifs `CC` & Audio vocal 48 kHz sans grésillement

* **Désactivés par défaut :** aucune surimpression texte indésirable au lancement d'une chaîne.
* **Bouton `CC` (dock lecteur) :** active ou coupe les pistes de sous-titres natives diffusées par la chaîne (WebVTT, CEA-608/708, DVB, Télétexte) via `SubtitleView` stylisé ; si la chaîne ne diffuse aucune piste `CC`, BurraTV t'affiche un message clair t'invitant à utiliser **🌿 Sous-titres IA seuls** dans **Trad IA**.
* **Sortie vocale 48 000 Hz :** élimine le rééchantillonneur matériel Android TV et les grésillements d'underrun en fin de phrase grâce aux fondus cosinus et à la queue de silence pur avant pause.

---

## 6. Chaînes en direct, Résolveur Temps Réel & Multi-Vue 2 chaînes

* **Triple Moteur (`TripleEnginePlayer.kt`) :** ExoPlayer HLS/DASH (4K/1080p/720p, auto-reconnect, garde-fou anti-gel 9 s, audio PCM pur pour Android TV), YouTube Live natif et Lecteur Web officiel avec AdBlock.
* **Résolveur Direct Temps Réel (`LiveStreamResolver.kt`) :** extrait en direct les `.m3u8` frais avec ton IP française pour **RTP 1/2/3/Internacional/Açores/Madeira**, **Aragón TV**, **Telemadrid INT** et **Andalucía TV** (exclusion stricte de *Canal Sur 2 / Accessible* et logo vert `atv` embarqué).
* **Multi-Vue 2 chaînes :** 2 matchs simultanés côte à côte (TV/paysage) ou superposés (portrait) avec bascule **Son A ↔ Son B**.

---

## 7. Guide TV (EPG), Replays Natifs & Téléchargement Hors Ligne

* **Onglet Guide :** grille horaire (*Maintenant*, *Ce soir*, prochains programmes), barre de progression temps réel et **Rappels**.
* **Onglet Replay :** hubs dédiés par chaîne/pays, navigateur intégré sans pub et **téléchargement hors ligne** (`OfflineReplayManager.kt`).

---

## 8. YouTube Sans Pub + SponsorBlock & 24 Comptes Diffuseurs

* **YouTube TV Sans Pub (`YouTubeTvScreen.kt`) :** interface télécommande et tactile, blocage des pubs vidéo/bannières et saut automatique **SponsorBlock**.
* **24 Comptes Diffuseurs (`BroadcasterAccountsManager.kt`) :** icône **Clé** en haut — mémorisation locale de tes identifiants gratuits (TF1+, M6+, France.tv, Arte, RTVE Play, Atresplayer, Canal Sur Más, RTP Play, Opto SIC, TVI Player, RTS, RTBF Auvio, DAZN…).

---

## 9. Mode Simple (Maman), Commande Vocale TV & Favoris Persistants

* **Mode Simple (Maman) :** touche **🟡 JAUNE** (ou `Réglages → Mode Simple`) — grandes cartes lisibles, favoris persistants toujours en haut, dock simplifié et retour exact sur la chaîne quittée.
* **Commande Vocale native (`VoiceSearchOverlay.kt`) :** anneau micro animé réactif, transcription temps réel, raccourcis 1-clic et bascule **Clavier TV**.

---

## 10. Auto-VPN, Sync GitHub (`Chaînes + Dumps` vs `Dumps seuls`), Dump TV & Tesla 15"

* **Auto-VPN par chaîne (`AutoVpnManager.kt`) :** tunnel **WireGuard natif intégré** (profils `.conf` par pays ES/PT/CH/BE/UK/DE/IE/IT) + FastestVPN/OpenVPN et proxies — activation et coupure automatiques selon la chaîne.
* **Sync GitHub flexible (`GitHubSyncManager.kt`) :** choisis dans **⚙️ Réglages → Sync GitHub** entre :
  * **`☁️ Chaînes + Dumps`** : synchronise tes favoris, chaînes perso et ordre sur TV, Mobile, Web et Tesla.
  * **`🩺 Dumps seuls`** : garde tes chaînes et favoris 100 % locaux sur cet appareil, tout en utilisant le PAT uniquement pour les Dumps Logs et mises à jour.
* **🩺 Dump Logs TV → GitHub en 1 clic :** dans **⚙️ Réglages** ou **🤖 Trad IA**, clique sur **`🩺 Dump Logs`** puis **`☁️ Envoyer GitHub`** depuis ta TV (publie `docs/data/last_dump.txt` via un commit `sync:` sans déclencher de compilation APK), puis ouvre **`📥 Lire GitHub`** → **`📋 Copier`** sur ton téléphone.
* **Mode Tesla 15" (`docs/tesla.html`) :** interface tactile dédiée écran central Tesla (Multi-Vue, Replays, YouTube, Sync GitHub).

---

## 11. Architecture 100 % Autonome (`latest.zip`), Compilation Automatique & Auto-Update

Une fois le workflow universel **`.github/workflows/build-apk.yml`** en place sur **`SupperFredo/BurraTV`** *(conserve aussi `debug_keystore.zip`)*, **chaque future mise à jour ne nécessite qu'un seul transfert : déposer `latest.zip` à la racine du dépôt**.

GitHub Actions exécute alors tout automatiquement :
1. **Job 1 (`update-catalog`, aussi exécuté toutes les 6h à `0 */6 * * *`) :**
   * Extrait **`README.md`**, **`core/`** et **`docs/`** depuis `latest.zip` tout en préservant **`docs/data/user_sync.json`** et **`docs/data/last_dump.txt`**.
   * Génère **`burratv_catalog.json`** et **`burratv.m3u`**, puis publie automatiquement le nouveau **`README.md`** en page d'accueil GitHub.
2. **Job 2 (`build-apk`, ignoré sur cron 6h et commits `sync:`) :**
   * Détecte automatiquement le numéro de version dans `latest.zip`.
   * Compile en parallèle l'**Édition Ultime** (`assembleFullDebug`) et l'**Édition Light** (`assembleLightDebug`).
   * Génère les notes de release directement depuis **`RELEASE_NOTES.md`** contenu dans `latest.zip` (avec poids exacts en Mo) et publie la release **Latest**.
3. **Mise à jour en 1 clic dans BurraTV :** **⚙️ Réglages → Vérifier mise à jour GitHub** (chaque édition met automatiquement à jour vers sa propre variante Ultime ou Light).
