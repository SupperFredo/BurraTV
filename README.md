<p align="center">
  <img src="docs/icon.svg" width="112" alt="Logo BurraTV" />
</p>

<h1 align="center">BurraTV v14.1 — Double Édition (Ultime & Light) · iPhone · iPad · Web · Tesla</h1>

<p align="center">
  <strong>Android TV (Sony · Hisense · Mi Box · Google TV) · Smartphone Android · iPhone & iPad (AirPlay + PiP) · Web PWA · Tesla 15" · M3U8</strong><br/>
  Interface OLED nouvelle génération sans icônes datées · Scan liens directs 4×/jour · Guide Matchs Sport 7 jours · Traduction & Doublage IA
</p>

---

## Téléchargements & Accès Directs (`SupperFredo/BurraTV`)

| Appareil / Plateforme | Lien permanent direct |
| :--- | :--- |
| **Android / Android TV — Édition Ultime** *(Complet + Packs hors ligne)* | [`BurraTV-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk) |
| **Android / Android TV — Édition Light** *(Ultra-léger · Idéal TV Hisense / Mi Box)* | [`BurraTV-light-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-light-latest.apk) |
| **iPhone & iPad** *(Web App Native · Raccourci Écran d'accueil · AirPlay · PiP · Matchs 7j)* | [`Ouvrir BurraTV iPhone / iPad`](https://SupperFredo.github.io/BurraTV/ios.html) |
| **Web / PC / Android Chrome** *(Raccourci App + Web PiP)* | [`Ouvrir BurraTV Web`](https://SupperFredo.github.io/BurraTV/) |
| **Tesla 15"** *(Multi-Vue + Replays + YouTube)* | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **Tesla Plein Écran (Mode Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **Playlist M3U8** *(TiviMate, Kodi, VLC, Apple TV)* | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **Sync Cloud** *(chaînes perso, ordre & favoris)* | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |
| **Dernier Dump Diagnostic TV → GitHub** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/last_dump.txt` |

---

## Comparatif : Édition Ultime vs Édition Light vs iPhone/iPad

Les deux éditions Android partagent la **même signature (`debug.keystore`)** : tu peux passer de l'une à l'autre sans perdre tes favoris, ta clé Gemini ni tes réglages.

| Fonctionnalité | **Ultime** (`BurraTV-latest.apk`) | **Light** (`BurraTV-light-latest.apk`) | **iPhone / iPad** (`ios.html`) |
| :--- | :---: | :---: | :---: |
| **Poids / Installation** | **~45–55 Mo** (APK) | **~16–22 Mo** (APK léger) | **0 Mo** *(Raccourci Safari)* |
| **Appareils recommandés** | Smartphones puissants & TV Sony | **TV Hisense, Mi Box 3** & mobiles légers | **Tous iPhone & iPad (iOS / iPadOS)** |
| **Guide Matchs 7 jours (LDC, Europa, Grands Championnats EU, Liga PT, NHL)** | ✅ | ✅ | ✅ |
| **Scan liens 4×/jour + Regroupement anti-doublons + Séparation Sport RU** | ✅ | ✅ | ✅ |
| **P+ / P- même dans les chaînes Site Web · 1×clic instantané · Retour 2 temps** | ✅ | ✅ | ✅ *(P- / P+)* |
| **PiP instantané (vidéo pure dès l'image 0) + Web PiP** | ✅ | ✅ | ✅ *(PiP iOS + AirPlay)* |
| **Traduction Gemini (Live, Studio Anti-429, Sous-titres IA seuls Éco API)** | ✅ | ✅ | — |
| **Compatible Dépôt GitHub Privé (via PAT)** | ✅ | ✅ | ✅ *(mode Privé intégré)* |
| **Packs hors ligne (ML Kit + Piper Jessica/Pierre & Kokoro + ASR Whisper)** | ✅ | ❌ *(exclus)* | ❌ |

---

## Table des matières

1. [Nouveautés majeures de la v14.1](#1-nouveautés-majeures-de-la-v141)
2. [Guide Matchs Sport 7 jours (LDC, Europa League, Foot Européen & NHL)](#2-guide-matchs-sport-7-jours-ldc-europa-league-foot-européen--nhl)
3. [Créer un raccourci sur iPhone, iPad et Android + Web PiP](#3-créer-un-raccourci-sur-iphone-ipad-et-android--web-pip)
4. [Télécommande Android TV (Retour 2 temps · P+/P- dans Web · 1×clic instantané)](#4-télécommande-android-tv-retour-2-temps--pp-dans-web--1clic-instantané)
5. [Scan quotidien (4×/jour), Regroupement des chaînes, Sport sans VPN & Zéro faux YouTube Live](#5-scan-quotidien-4jour-regroupement-des-chaînes-sport-sans-vpn--zéro-faux-youtube-live)
6. [Traduction & Doublage Vocal IA (Audio 48 kHz · Éco Sous-titres · Hors Ligne)](#6-traduction--doublage-vocal-ia-audio-48-khz--éco-sous-titres--hors-ligne)
7. [Passer le dépôt en Privé (Android/TV + Cloudflare Pages pour iPhone/iPad/Tesla)](#7-passer-le-dépôt-en-privé-androidtv--cloudflare-pages-pour-iphoneipadtesla)
8. [Pipeline 100 % Autonome (`latest.zip`)](#8-pipeline-100--autonome-latestzip)

---

## 1. Nouveautés majeures de la v14.1

* **Playlists M3U externes auto-rafraîchies (Réglages) :** colle 1 ou plusieurs URLs `.m3u` / `.m3u8` personnelles — BurraTV les recharge automatiquement au démarrage et à chaque actualisation, puis **fusionne leurs flux en priorité #1 (`HLS #1`)** directement dans les cartes existantes sans créer de doublons (synchronisable aussi sur ta TV via GitHub Sync).
* **Guide Matchs Sport 7 jours (onglet Guide → `Matchs 7j`) :** récupère automatiquement tous les jours en avance les matchs de **Ligue des Champions, Europa League, Conference League, Ligue 1, Premier League, LaLiga, Serie A, Bundesliga, Liga Portugal et NHL**, avec renvoi en 1 clic vers les chaînes correspondantes (liens directs sans VPN prioritaires) + bouton **Actualiser** manuel.
* **Interface Nouvelle Génération épurée :** remplacement des flammes et anciens emojis par des icônes vectorielles Material3 (Android/TV) et SVG minimalistes (Web/iOS), alignées avec le nouveau logo sans cercles.
* **1×clic instantané sur tous les boutons (`Trad IA`, `CC`…) :** suppression des 19 doublons `.focusable() + .clickable()` et libellé stable `Trad IA · ON` — plus jamais besoin d'appuyer longtemps.
* **Touche RETOUR télécommande en 2 temps :** 1er appui masque uniquement la barre horizontale des fonctions ; 2e appui quitte la vidéo vers la grille de chaînes.
* **P+ / P- actifs même dans les chaînes Site Web :** interception matérielle `dispatchKeyEvent` + boutons `P-` / `P+` dédiés dans le navigateur intégré.
* **PiP instantané sans attente :** détection `onPictureInPictureModeChanged` + `setSeamlessResizeEnabled(true)` (vidéo pure dès l'image 0) + Web PiP sur navigateur et iPhone/iPad.
* **Regroupement automatique des doublons & Séparation stricte Sport RU :** fusion automatique des chaînes portant le même nom (TF1, M6, Sport TV 1–5, beIN 1–3, RMC 1–3, RTS 2, RTBF, ZDF…) avec priorité absolue aux liens directs fonctionnels, séparation des flux russes/cyrilliques et suppression stricte des faux `YouTube Live` inactifs.
* **Raccourci iPhone / iPad / Android (`docs/ios.html`) & Compatibilité Dépôt Privé :** lecteur Safari HLS natif, AirPlay, PiP, `apple-touch-icon.png` et support du PAT GitHub dans l'APK comme dans la Web App.

---

## 2. Guide Matchs Sport 7 jours (LDC, Europa League, Foot Européen & NHL)

Dans l'onglet **Guide**, sélectionne **`Matchs 7j`** (sur Android, Android TV et iPhone/iPad) :
* Filtres rapides : **Tous**, **LDC & Europa**, **Foot Européen** (Ligue 1, Premier League, LaLiga, Serie A, Bundesliga, Liga Portugal) et **NHL Hockey**.
* Mise à jour automatique **4×/jour** par GitHub Actions + bouton **Actualiser** manuel en direct depuis l'application.
* Chaque fiche affiche la compétition, l'horaire français (ou le score en direct), les diffuseurs et des boutons directs vers les chaînes correspondantes (les chaînes avec flux direct sans VPN apparaissent en vert en premier).

---

## 3. Créer un raccourci sur iPhone, iPad et Android + Web PiP

* **iPhone & iPad :** ouvre [`https://SupperFredo.github.io/BurraTV/ios.html`](https://SupperFredo.github.io/BurraTV/ios.html) dans **Safari** → bouton **Partager** → **« Sur l'écran d'accueil »** → **Ajouter**. L'icône BurraTV s'installe en plein écran avec **HLS natif**, **PiP** et **AirPlay**.
* **Android (raccourci Web) :** ouvre la page dans **Chrome** et appuie sur **Raccourci** (ou menu **⋮ → Ajouter à l'écran d'accueil**).
* **Web PiP :** bouton **PiP** disponible sur `ios.html` et `index.html` pour détacher la vidéo en fenêtre flottante sur Safari, Chrome et Edge.

---

## 4. Télécommande Android TV (Retour 2 temps · P+/P- dans Web · 1×clic instantané)

| Touche | Pendant la vidéo (barre masquée) | Barre horizontale ouverte | Chaîne Site Web |
| :--- | :--- | :--- | :--- |
| **RETOUR** | Quitte vers la grille de chaînes | **Masque uniquement la barre** *(2e appui = quitte)* | Retour page / 2×Retour = quitte |
| **P+ / P-** | Chaîne suivante / précédente | Chaîne suivante / précédente | **Chaîne suivante / précédente** |
| **OK** | Affiche la barre horizontale | **1 appui simple active immédiatement** | Clic au curseur |
| **Rouge / Vert / Jaune / Bleu** | Favori / Trad IA / Source / Assistant IA | Favori / Trad IA / Source / Assistant IA | — |

---

## 5. Scan quotidien (4×/jour), Regroupement des chaînes, Sport sans VPN & Zéro faux YouTube Live

* `core/build_catalog.py` scanne automatiquement toutes les **6 heures** TDTChannels, M3UPT, Schumijo FR, Free-TV (ES/PT/FR/UK/DE/IT/CH/BE/CA/US) et IPTV-org (11 pays + Sport), vérifie chaque flux HLS, exclut strictement les flux russes/cyrilliques des chaînes Sport PT/FR et ne conserve `YouTube Live` que lorsqu'un vrai direct est actif.
* Toutes les sources portant le même nom (y compris si tu importes ta propre liste M3U personnelle dans **Réglages**) sont **regroupées sur une seule carte** avec le lien HLS fonctionnel placé automatiquement en **#1** avant le site officiel.

---

## 6. Traduction & Doublage Vocal IA (Audio 48 kHz · Éco Sous-titres · Hors Ligne)

* **Sous-titres IA seuls sans voix (Éco API) :** bouton 1-clic dans **Trad IA** (0 appel TTS, pause auto vidéo/inactif, compteur de requêtes API).
* **Audio vocal 48 000 Hz natif Android TV :** zéro grésillement ni coupure en fin de phrase.
* **Sous-titres `CC` :** désactivés par défaut, affichage natif ExoPlayer stylisé dès activation manuelle.
* **Édition Ultime :** voix locales **Piper (`Jessica`, `Pierre`) & `Kokoro v1.0`** + **Whisper Base/Tiny** (`sherpa-onnx-v1.12.14`).

---

## 7. Passer le dépôt en Privé (Android/TV + Cloudflare Pages pour iPhone/iPad/Tesla)

1. **Android & Android TV :** colle ton GitHub PAT (*Read-only* pour les proches, *Read & write* pour toi) dans **Réglages → Sync GitHub** (`CatalogRepository` et `AppUpdater` authentifient automatiquement le catalogue et les APK privés).
2. **iPhone, iPad, Web & Tesla :** GitHub Pages gratuit étant réservé aux dépôts publics, connecte gratuitement **Cloudflare Pages** à ton dépôt privé `SupperFredo/BurraTV` (répertoire de sortie : `docs`), puis saisis ton PAT lecture seule dans le bouton **Privé** de `ios.html`.

---

## 8. Pipeline 100 % Autonome (`latest.zip`)

Déposer uniquement **`latest.zip`** à la racine de `SupperFredo/BurraTV` met automatiquement à jour ce **`README.md`**, **`docs/`** (iPhone/iPad/Web/Tesla), le catalogue 4×/jour, les **2 APK (Ultime + Light)** signés avec le même `debug_keystore.zip` et la release **Latest**.
