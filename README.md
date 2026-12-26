<p align="center">
  <img src="docs/icon.svg" width="116" alt="Logo BurraTV" />
</p>

<h1 align="center">BurraTV v15.0 — Double Édition (Ultime & Light) · Android TV · Mobile · iPhone · iPad · Web · Tesla</h1>

<p align="center">
  <strong>Direct · Guide EPG &amp; Matchs Sport 7j · Replays Hors Ligne · Playlists M3U Auto-Rafraîchies · YouTube Sans Pub · Auto-VPN · Traduction &amp; Doublage IA</strong><br/>
  Interface OLED sombre nouvelle génération à accents rouge racing (<code>#E50914</code>) · Icônes vectorielles épurées · Zéro abonnement requis
</p>

---

## 📥 Téléchargements & Accès Directs (`SupperFredo/BurraTV`)

| Plateforme / Usage | Lien permanent direct |
| :--- | :--- |
| **Android & Android TV — Édition Ultime** *(Complet + Packs IA hors ligne)* | [`BurraTV-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk) |
| **Android & Android TV — Édition Light** *(Ultra-léger · Idéal TV Hisense / Mi Box)* | [`BurraTV-light-latest.apk`](https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-light-latest.apk) |
| **iPhone & iPad** *(Web App Native · Raccourci Écran d'accueil · AirPlay · PiP · Matchs 7j)* | [`Ouvrir BurraTV iPhone / iPad`](https://SupperFredo.github.io/BurraTV/ios.html) |
| **Web / PC / Android Chrome** *(Raccourci App + Web PiP)* | [`Ouvrir BurraTV Web`](https://SupperFredo.github.io/BurraTV/) |
| **Mode Tesla 15"** *(Multi-Vue + Replays + YouTube)* | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **Tesla Plein Écran (Mode Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **Playlist M3U8** *(TiviMate, Kodi, VLC, Apple TV)* | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **Sync Cloud** *(favoris, ordre, chaînes perso & URLs M3U)* | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |
| **Dernier Dump Diagnostic TV → GitHub** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/last_dump.txt` |

---

## 📦 Comparatif : Édition Ultime vs Édition Light vs iPhone/iPad

Les deux éditions Android partagent la **même signature (`debug.keystore`)** : tu peux passer d'Ultime à Light (ou inversement) sans perdre tes favoris, ta clé Gemini, tes URLs M3U ni tes réglages. La mise à jour directe dans l'appli suit automatiquement l'édition installée.

| Fonctionnalité | **Ultime** (`BurraTV-latest.apk`) | **Light** (`BurraTV-light-latest.apk`) | **iPhone / iPad** (`ios.html`) |
| :--- | :---: | :---: | :---: |
| **Poids / Installation** | **~45–55 Mo** (APK compressé) | **~16–22 Mo** (APK ultra-léger) | **0 Mo** *(Raccourci Safari)* |
| **Appareils recommandés** | Smartphones puissants & TV Sony | **TV Hisense, Mi Box 3** & mobiles légers | **Tous iPhone & iPad (iOS / iPadOS)** |
| **Guide Matchs Sport 7 jours (LDC, Europa, Foot EU, Liga PT, NHL)** | ✅ | ✅ | ✅ |
| **Playlists M3U externes auto-rafraîchies + Fusion priorité #1** | ✅ | ✅ | Sync Favoris + M3U |
| **Scan quotidien 4×/jour + Regroupement doublons + Séparation Sport RU** | ✅ | ✅ | ✅ |
| **1×clic instantané · Retour 2 temps · P+/P- dans Site Web · PiP immédiat** | ✅ | ✅ | ✅ *(P- / P+ / PiP / AirPlay)* |
| **Traduction Gemini (Live Simultané, Studio Anti-429, Sous-titres IA seuls Éco API)** | ✅ | ✅ | — |
| **Audio vocal 48 kHz sans grésillement + Sous-titres CC natifs (OFF par défaut)** | ✅ | ✅ | — |
| **Auto-VPN WireGuard, YouTube Sans Pub, Guide EPG, Replays, Mode Maman, Dump TV** | ✅ | ✅ | — |
| **Compatible Dépôt GitHub Privé (PAT)** | ✅ | ✅ | ✅ *(mode Privé intégré)* |
| **Packs hors ligne (ML Kit + Voix Piper Jessica/Pierre & Kokoro + ASR Whisper)** | ✅ | ❌ *(exclus pour préserver RAM & stockage)* | ❌ |

---

## 📑 Table des matières

1. [Nouveautés majeures de la v15.0](#1-nouveautés-majeures-de-la-v150)
2. [Guide complet de la télécommande Android TV (Codes couleurs · Retour 2 temps · P+/P-)](#2-guide-complet-de-la-télécommande-android-tv-codes-couleurs--retour-2-temps--pp-)
3. [Commandes tactiles Smartphone, PiP instantané (image 0), Mini-Lecteur & Chromecast](#3-commandes-tactiles-smartphone-pip-instantané-image-0-mini-lecteur--chromecast)
4. [iPhone, iPad & Web PWA : Raccourci Écran d'accueil, AirPlay & Web PiP](#4-iphone-ipad--web-pwa--raccourci-écran-daccueil-airplay--web-pip)
5. [Guide TV (EPG) & Guide Matchs Sport 7 Jours (LDC, Europa, Foot EU & NHL)](#5-guide-tv-epg--guide-matchs-sport-7-jours-ldc-europa-foot-eu--nhl)
6. [Playlists M3U Auto-Rafraîchies, Scan Quotidien (4×/jour), Regroupement & Zéro Faux YouTube Live](#6-playlists-m3u-auto-rafraîchies-scan-quotidien-4jour-regroupement--zéro-faux-youtube-live)
7. [Traduction & Doublage Vocal IA (Live Simultané, Éco Sous-titres, Anti-429 & 100 % Hors Ligne)](#7-traduction--doublage-vocal-ia-live-simultané-éco-sous-titres-anti-429--100--hors-ligne)
8. [Sous-titres natifs `CC` (OFF par défaut) & Audio vocal 48 kHz sans grésillement](#8-sous-titres-natifs-cc-off-par-défaut--audio-vocal-48-khz-sans-grésillement)
9. [Triple Moteur Vidéo, Résolveur Direct Temps Réel & Multi-Vue 2 Chaînes](#9-triple-moteur-vidéo-résolveur-direct-temps-réel--multi-vue-2-chaînes)
10. [Replays Natifs, Téléchargement Hors Ligne, YouTube Sans Pub & 24 Comptes Diffuseurs](#10-replays-natifs-téléchargement-hors-ligne-youtube-sans-pub--24-comptes-diffuseurs)
11. [Mode Simple (Maman), Commande Vocale TV & Favoris Persistants](#11-mode-simple-maman-commande-vocale-tv--favoris-persistants)
12. [Auto-VPN, Sync GitHub (`Chaînes + Dumps` vs `Dumps seuls`), Dump TV, Dépôt Privé & Tesla 15"](#12-auto-vpn-sync-github-chaînes--dumps-vs-dumps-seuls-dump-tv-dépôt-privé--tesla-15)
13. [Architecture 100 % Autonome (`latest.zip`), Double Build & Mise à jour OTA](#13-architecture-100--autonome-latestzip-double-build--mise-à-jour-ota)

---

## 1. Nouveautés majeures de la v15.0

* **Scores Sportifs Vraiment en Direct (style FNL-TV) & Rechargement des Guides (`v15.0`) :**
  * **Mises à jour temps réel sans cache (`FORCE_NETWORK`) :** ouverture de **Guide → Matchs Sports** interroge instantanément ESPN en direct (plus jamais bloqué sur l'ancien snapshot 6h GitHub) + **rafraîchissement automatique toutes les 30 secondes** tant que l'onglet est ouvert (sur Android, TV et Web).
  * **Affichage Tableau de Score Pro :** logos officiels des deux équipes, score centré en grand (`0 - 1` / `VS`), chronomètre/mi-temps exact (`EN DIRECT · HT`, `67'`, `2nd 14:20`), diffuseurs, **11 filtres compétitions** (`Tous · LDC · Europa · Conférence · Ligue 1 · LaLiga · Premier L. · Serie A · Bundesliga · Liga PT · NHL`), chaînes directes en 1 clic et bouton **`Rappel`**.
  * **Rechargement manuel de TOUS les guides :** bouton **`Direct HH:mm`** / **`Actualiser`** sur Matchs Sports + bouton **`Recharger EPG`** sur `En cours / Ce soir / Demain` + actualisation globale via le bouton `↻` en haut.
* **Finition OLED sans cadres parasites & Étoiles grises (`★`) partout :**
  * **Suppression des cadres blancs autour des cartes, pilules, en-tête et tiroir :** seul l'élément actuellement sélectionné affiche un cadre de focus net (sans aucun rognage sur les bords des grilles et barres sur Android TV).
  * **Étoile grise uniforme (`#B4B4C8`) à la place de tous les cœurs :** affichée sur **toutes** les cartes favorites (y compris sur Android TV), dans le Tiroir `Chaînes`, le lecteur plein écran, le Mode Simple et la Web App (`ios.html` / `index.html`).
* **Mode `Organiser` entièrement refondu & 100 % fonctionnel (Android · Pliable · Android TV · Web/iOS) :**
  * **Bug critique résolu :** les chaînes favorites ne bloquent plus le réordonnancement (`customOrder` prioritaire + synchro `favorites`) — **`◀`**, **`▶`**, **`#1`** et les flèches TV déplacent désormais **100 % des chaînes** immédiatement.
  * **Smartphone & Pliable :** badge `#N` en haut à droite + **4 boutons vectoriels pleine largeur** (`◀`, `▶`, `#1`, crayon `Modifier` — fini le texte vertical coupé !) + **déplacement en 2 appuis** (touche une chaîne puis touche la destination).
  * **Android TV :** 1 seul focus propre par carte (`OK` saisir → flèches `◀ ▶ ▲ ▼` déplacer avec suivi automatique du scroll → `OK` poser · **`🟡 Jaune`** modifier · **`🔴 Rouge`** placer en `#1` · **`Retour`** quitter).
  * **Web / iPhone / iPad :** bouton **`Organiser`** ajouté dans `ios.html` & `index.html` (réordonner, 2-taps, modifier ou masquer).
* **Fix définitif cache Web (`docs/sw.js` Network-First) :** purge automatique des anciens caches PWA (`burratv-pwa-v5`) et téléchargement prioritaire de la dernière version en ligne à chaque ouverture sur `ios.html`, `index.html` et `tesla.html`.
* **Déblocage CORS/HTTP sur Web, iPhone, iPad & Tesla (Proxy HLS Cloudflare Worker) :** script prêt à coller **`cloudflare/cloudflare_hls_proxy.js`** (100 000 req/jour gratuites sur Cloudflare Workers) + bascule automatique dans **Réglages → URL Proxy HLS** pour lire toutes les chaînes bloquées en navigateur.
* **Traduction IA en direct sur les Web Apps (`ios.html`, `index.html`, `tesla.html`) :** nouveau bouton **`Trad IA`** dans le lecteur Web — capture audio temps réel (`Web Audio API` 16 kHz + détection de silence VAD), rotation **Anti-429** Gemini, mode **Sous-titres seuls (Éco API)** ou **Sous-titres + Voix doublée (Web Speech gratuit)**.
* **Design Monochrome Gris (`#B4B4C8`) 100 % unifié (Android · TV · Réglages · Web · iPhone/iPad · Tesla 15") :** suppression de **tous** les vieux emojis et icônes colorées dépareillées (y compris le double cadenas `🔒 🔒` du lecteur, les réglages, la recherche vocale, YouTube TV et `tesla.html`) au profit d'icônes vectorielles épurées de nouvelle génération.
* **Démarrage vidéo instantané sur l'interface Web (`ios.html` & `index.html`) :** lance automatiquement au démarrage la **dernière chaîne regardée** (ou le premier favori / flux HLS direct disponible), avec fond noir OLED propre (fini l'icône d'image cassée) et bouton 1-clic **`Activer le son`** si le navigateur impose le démarrage muet.
* **Chaîne dédiée `NHL Network` restaurée :** séparée proprement de `DAZN NHL` pour qu'elle ne soit plus jamais absorbée dans le catalogue et directement reliée en #1 dans le guide **Matchs NHL**.
* **Tiroir de Zapping Rapide (`Chaînes`, style FNL-TV) sans couper la vidéo :** nouveau bouton **`Chaînes`** dans l'OSD du lecteur plein écran (et raccourci **`◀ Gauche`** sur télécommande Android TV quand l'OSD est masqué) ouvrant un panneau latéral translucide ultra-fluide (60 FPS sur Android TV sans blur lourd) avec **recherche instantanée**, filtres **Tout / Favoris / Sport / FR / ES / PT**, logos, numéros et zapping en **1 clic** sans quitter le direct (disponible aussi sur la Web App `ios.html` / `index.html`).
* **Bouton rapide `Muet` / `Son` dans l'OSD :** coupe ou rétablit instantanément le son du direct en 1 appui.
* **Design uniforme nouvelle génération (Android & Web) :** tous les icônes (AirPlay, Chromecast, PiP, Cast, Micro, IA, Réglages, Clé, Bouclier) passent au **gris métallisé monochrome uniforme (`#B4B4C8`)**, les parenthèses descriptives `(LDC ...)`, `(SAT)`, `(Équipe ...)` sont supprimées sur 100 % des chaînes, et **Chromecast** est intégré directement dans l'interface Web (`ios.html` & `index.html`).
* **Fix Guide Matchs Sport 14j (ESPN parallèle + secours TheSportsDB) :** correction du moteur qui restait à 0 match — les matchs LDC, Europa, Conference, Ligue 1, Premier League, LaLiga, Serie A, Bundesliga, Liga Portugal et NHL chargent en ~1,5 s automatiquement au démarrage et sur `Actualiser`.
* **Fix Mini-PiP → PiP Système & Web App adaptative :** passer du Mini-Lecteur intégré vers le PiP extérieur affiche désormais la vidéo immédiatement sans écran noir ; la Web App fusionne tous les doublons (`TF1`, `M6`, `beIN`, `RMC`, `NHL`, `user_sync`, M3U externes) avec choix de flux sans jamais ouvrir automatiquement `myTF1`.
* **Playlists M3U externes auto-rafraîchies (`⚙️ Réglages`) :** ajoute 1 ou plusieurs URLs `.m3u` / `.m3u8` personnelles (1 par ligne). BurraTV les télécharge automatiquement au démarrage et sur actualisation manuelle (`Rafraîchir M3U`), puis **fusionne leurs flux en priorité #1 (`HLS #1`)** directement dans tes cartes existantes (`TF1`, `M6`, `beIN SPORTS 1–3`, `RMC Sport 1–3`, `Sport TV 1–5`, `RTS 2`, `RTBF`, `ZDF`…) sans créer de doublon — et synchronise tes URLs M3U vers ta TV via GitHub Sync.
* **Guide Matchs Sport 7 jours (`Guide → Matchs 7j`) :** calendrier automatique sur 7 jours des matchs **Ligue des Champions**, **Europa League**, **Conference League**, **Ligue 1**, **Premier League**, **LaLiga**, **Serie A**, **Bundesliga**, **Liga Portugal** et **NHL**, avec renvoi en 1 clic vers les chaînes correspondantes (flux directs sans VPN en vert en premier) + bouton **Actualiser** manuel.
* **Appui simple instantané sur tous les boutons (`Trad IA`, `CC`, `Multi-Vue`, `Veille`…) :** suppression de 19 doublons `.focusable() + .clickable()` dans Jetpack Compose + libellé stable `Trad IA · ON` qui ne décale plus la barre horizontale. Fini l'appui long !
* **Touche RETOUR télécommande en 2 temps :**
  * **1er appui sur RETOUR** quand la barre horizontale des fonctions est affichée → **masque uniquement la barre** (la vidéo continue).
  * **2e appui sur RETOUR** (barre masquée) → **quitte la vidéo** vers la grille de chaînes.
* **Boutons `P+` / `P-` fonctionnels même dans une chaîne Site Web :** interception matérielle prioritaire dans `MainActivity.dispatchKeyEvent` + boutons `P-` / `P+` intégrés dans le navigateur TV.
* **PiP instantané sans attente + Web PiP :** détection `onPictureInPictureModeChanged` + `setSeamlessResizeEnabled(true)` (Android 12+) — masque l'OSD dès l'image 0 pour afficher immédiatement la vidéo pure, + Web PiP sur navigateur et iPhone/iPad.
* **Interface Nouvelle Génération & Logo minimaliste sans cercles :** suppression des flammes et icônes datées au profit d'icônes vectorielles Material3 (Android/TV) et SVG (Web/iOS), avec nouveau logo géométrique blanc & rouge racing sur fond OLED.
* **Web App dédiée iPhone & iPad (`docs/ios.html`) + Raccourci Écran d'accueil + Mode Dépôt Privé (PAT)** intégré sur Android, TV et Web.

---

## 2. Guide complet de la télécommande Android TV (Codes couleurs · Retour 2 temps · P+/P-)

### 🎨 Codes Couleurs Télécommande (accès instantané en 1 clic)

| Touche couleur | Écran Accueil / Grille | Pendant la lecture Vidéo |
| :--- | :--- | :--- |
| **🔴 ROUGE** | Bascule **Favoris ↔ Toutes les chaînes** | **Ajouter / Retirer des Favoris** *(chaîne en cours)* |
| **🟢 VERTE** | Ouvre le **Sélecteur Auto-VPN rapide** | Ouvre le panneau **Trad IA** *(doublage, éco sous-titres, voix)* |
| **🟡 JAUNE** | Bascule **Mode Simple (Maman) ↔ Mode Complet** | **Changer de source** (`Live #1` → `HLS #2` → `Web`) |
| **🔵 BLEUE** | Ouvre **YouTube TV Sans Pub** | Ouvre l'**Assistant IA BurraTV** |

### 🎮 Pavé directionnel, Zapping `P+/P-`, Retour en 2 temps & Site Web

| Touche télécommande | Vidéo (barre masquée) | Barre horizontale ouverte | Chaîne Site Web |
| :--- | :--- | :--- | :--- |
| **RETOUR (`BACK`)** | **Quitte la vidéo** → grille des chaînes *(retour sur la même chaîne)* | **1er appui : masque uniquement la barre** *(2e appui : quitte la vidéo)* | Page précédente / double-appui = quitter |
| **`P+` / `P-` (`CH+` / `CH-`)** | Chaîne suivante / précédente | Chaîne suivante / précédente | **Chaîne suivante / précédente** *(zapping direct)* |
| **`OK` / Centre** | Affiche la barre horizontale + focus | **1 appui simple** active immédiatement le bouton sélectionné | Clic à l'emplacement du curseur virtuel |
| **`◀` Gauche / `▶` Droite** | **`◀` ouvre le Tiroir Chaînes** · `▶` ouvre la barre horizontale | Navigue sur tous les boutons (`Trad IA`, `CC`, `Multi-Vue`, `Veille`, `Replay`, sources…) | Déplace le curseur virtuel |
| **`▲` Haut / `▼` Bas** | Zappe chaîne suivante / précédente | Navigue entre la barre haute et le dock bas | Déplace le curseur virtuel |
| **`MENU`** | Affiche la barre horizontale | Masque la barre horizontale | Active / désactive la souris virtuelle TV |
| **`0` à `9` (Pavé numérique)** | Zapping direct par numéro de chaîne | Zapping direct par numéro de chaîne | — |

---

## 3. Commandes tactiles Smartphone, PiP instantané (image 0), Mini-Lecteur & Chromecast

* **Afficher / Masquer l'OSD vidéo :** 1 appui simple n'importe où sur la vidéo (bande supérieure sur source Web/YouTube).
* **PiP Système instantané (`PiP Ext` ou touche Accueil) :** dès l'image 0, BurraTV masque tout l'habillage et bascule sur la vidéo pure 16:9 sans attente (`setSeamlessResizeEnabled` + `setAutoEnterEnabled` sur Android 12+).
* **Mini-Lecteur PiP dans l'application (`Mini` ou flèche `⌄`) :** réduit le direct en fenêtre flottante 16:9 dégagée et déplaçable au doigt tout en naviguant sur **Direct**, **Guide / Matchs 7j**, **Replays** et **Réglages** **sans aucun rechargement vidéo** (1 appui = plein écran, `×` = fermer, appui long = contrôles).
* **Chromecast intégré (`Cast`) :** bouton directement sur l'écran vidéo avec bascule **Auto-Cast** dès qu'une TV est connectée.
* **Verrouillage tactile (`Verrouiller`)** et **Minuteur de veille (`Veille`)** accessibles en 1 appui dans la barre basse.

---

## 4. iPhone, iPad & Web PWA : Raccourci Écran d'accueil, AirPlay & Web PiP

BurraTV dispose d'une Web App dédiée **iOS / iPadOS / Web** (`docs/ios.html`) et d'une interface PC/Chrome (`docs/index.html`) :

* **Créer le raccourci sur iPhone & iPad :**
  1. Ouvre **[https://SupperFredo.github.io/BurraTV/ios.html](https://SupperFredo.github.io/BurraTV/ios.html)** dans **Safari**.
  2. Appuie sur **Partager** (`⬆️`) → **« Sur l'écran d'accueil »** → **Ajouter**.
  3. L'icône BurraTV (`apple-touch-icon.png` 180×180) s'ouvre en plein écran natif (zones sûres Dynamic Island/iPad), avec **HLS natif Safari**, **AirPlay**, **PiP**, **Matchs 7j**, **P- / P+** et synchronisation des favoris.
* **Créer le raccourci Web sur Android / PC :** appuie sur le bouton **Raccourci** dans l'en-tête (`beforeinstallprompt` Chrome/Edge) ou menu **⋮ → Ajouter à l'écran d'accueil**.
* **Web PiP :** bouton **PiP** intégré dans `ios.html` et `index.html` (compatible Safari `webkitSetPresentationMode` et Chrome/Edge `requestPictureInPicture`).

---

## 5. Guide TV (EPG) & Guide Matchs Sport 7 Jours (LDC, Europa, Foot EU & NHL)

L'onglet **Guide** propose 4 vues rapides :
* **`Matchs 7j` :** programme automatique des 7 prochains jours pour **UEFA Champions League**, **Europa League**, **Conference League**, **Ligue 1**, **Premier League**, **LaLiga**, **Serie A**, **Bundesliga**, **Liga Portugal** et **NHL Hockey**.
  * Filtres rapides : **Tous · LDC & Europa · Foot Européen · NHL Hockey**.
  * Heure française ou **score en direct**, diffuseurs et **boutons d'accès direct aux chaînes** (chaînes avec flux direct sans VPN en vert en premier).
  * Mise à jour automatique **4×/jour** + bouton **Actualiser** manuel en direct.
* **`En cours` · `Ce soir` · `Demain` :** grille XMLTV multi-pays (FR, ES, PT) avec barre de progression en direct et **Rappels programmés** avec alerte de zapping en 1 clic.

---

## 6. Playlists M3U Auto-Rafraîchies, Scan Quotidien (4×/jour), Regroupement & Zéro Faux YouTube Live

* **Scores Sportifs Vraiment en Direct (style FNL-TV) & Rechargement des Guides (`v15.0`) :**
  * **Mises à jour temps réel sans cache (`FORCE_NETWORK`) :** ouverture de **Guide → Matchs Sports** interroge instantanément ESPN en direct (plus jamais bloqué sur l'ancien snapshot 6h GitHub) + **rafraîchissement automatique toutes les 30 secondes** tant que l'onglet est ouvert (sur Android, TV et Web).
  * **Affichage Tableau de Score Pro :** logos officiels des deux équipes, score centré en grand (`0 - 1` / `VS`), chronomètre/mi-temps exact (`EN DIRECT · HT`, `67'`, `2nd 14:20`), diffuseurs, **11 filtres compétitions** (`Tous · LDC · Europa · Conférence · Ligue 1 · LaLiga · Premier L. · Serie A · Bundesliga · Liga PT · NHL`), chaînes directes en 1 clic et bouton **`Rappel`**.
  * **Rechargement manuel de TOUS les guides :** bouton **`Direct HH:mm`** / **`Actualiser`** sur Matchs Sports + bouton **`Recharger EPG`** sur `En cours / Ce soir / Demain` + actualisation globale via le bouton `↻` en haut.
* **Finition OLED sans cadres parasites & Étoiles grises (`★`) partout :**
  * **Suppression des cadres blancs autour des cartes, pilules, en-tête et tiroir :** seul l'élément actuellement sélectionné affiche un cadre de focus net (sans aucun rognage sur les bords des grilles et barres sur Android TV).
  * **Étoile grise uniforme (`#B4B4C8`) à la place de tous les cœurs :** affichée sur **toutes** les cartes favorites (y compris sur Android TV), dans le Tiroir `Chaînes`, le lecteur plein écran, le Mode Simple et la Web App (`ios.html` / `index.html`).
* **Mode `Organiser` entièrement refondu & 100 % fonctionnel (Android · Pliable · Android TV · Web/iOS) :**
  * **Bug critique résolu :** les chaînes favorites ne bloquent plus le réordonnancement (`customOrder` prioritaire + synchro `favorites`) — **`◀`**, **`▶`**, **`#1`** et les flèches TV déplacent désormais **100 % des chaînes** immédiatement.
  * **Smartphone & Pliable :** badge `#N` en haut à droite + **4 boutons vectoriels pleine largeur** (`◀`, `▶`, `#1`, crayon `Modifier` — fini le texte vertical coupé !) + **déplacement en 2 appuis** (touche une chaîne puis touche la destination).
  * **Android TV :** 1 seul focus propre par carte (`OK` saisir → flèches `◀ ▶ ▲ ▼` déplacer avec suivi automatique du scroll → `OK` poser · **`🟡 Jaune`** modifier · **`🔴 Rouge`** placer en `#1` · **`Retour`** quitter).
  * **Web / iPhone / iPad :** bouton **`Organiser`** ajouté dans `ios.html` & `index.html` (réordonner, 2-taps, modifier ou masquer).
* **Fix définitif cache Web (`docs/sw.js` Network-First) :** purge automatique des anciens caches PWA (`burratv-pwa-v5`) et téléchargement prioritaire de la dernière version en ligne à chaque ouverture sur `ios.html`, `index.html` et `tesla.html`.
* **Déblocage CORS/HTTP sur Web, iPhone, iPad & Tesla (Proxy HLS Cloudflare Worker) :** script prêt à coller **`cloudflare/cloudflare_hls_proxy.js`** (100 000 req/jour gratuites sur Cloudflare Workers) + bascule automatique dans **Réglages → URL Proxy HLS** pour lire toutes les chaînes bloquées en navigateur.
* **Traduction IA en direct sur les Web Apps (`ios.html`, `index.html`, `tesla.html`) :** nouveau bouton **`Trad IA`** dans le lecteur Web — capture audio temps réel (`Web Audio API` 16 kHz + détection de silence VAD), rotation **Anti-429** Gemini, mode **Sous-titres seuls (Éco API)** ou **Sous-titres + Voix doublée (Web Speech gratuit)**.
* **Design Monochrome Gris (`#B4B4C8`) 100 % unifié (Android · TV · Réglages · Web · iPhone/iPad · Tesla 15") :** suppression de **tous** les vieux emojis et icônes colorées dépareillées (y compris le double cadenas `🔒 🔒` du lecteur, les réglages, la recherche vocale, YouTube TV et `tesla.html`) au profit d'icônes vectorielles épurées de nouvelle génération.
* **Démarrage vidéo instantané sur l'interface Web (`ios.html` & `index.html`) :** lance automatiquement au démarrage la **dernière chaîne regardée** (ou le premier favori / flux HLS direct disponible), avec fond noir OLED propre (fini l'icône d'image cassée) et bouton 1-clic **`Activer le son`** si le navigateur impose le démarrage muet.
* **Chaîne dédiée `NHL Network` restaurée :** séparée proprement de `DAZN NHL` pour qu'elle ne soit plus jamais absorbée dans le catalogue et directement reliée en #1 dans le guide **Matchs NHL**.
* **Tiroir de Zapping Rapide (`Chaînes`, style FNL-TV) sans couper la vidéo :** nouveau bouton **`Chaînes`** dans l'OSD du lecteur plein écran (et raccourci **`◀ Gauche`** sur télécommande Android TV quand l'OSD est masqué) ouvrant un panneau latéral translucide ultra-fluide (60 FPS sur Android TV sans blur lourd) avec **recherche instantanée**, filtres **Tout / Favoris / Sport / FR / ES / PT**, logos, numéros et zapping en **1 clic** sans quitter le direct (disponible aussi sur la Web App `ios.html` / `index.html`).
* **Bouton rapide `Muet` / `Son` dans l'OSD :** coupe ou rétablit instantanément le son du direct en 1 appui.
* **Design uniforme nouvelle génération (Android & Web) :** tous les icônes (AirPlay, Chromecast, PiP, Cast, Micro, IA, Réglages, Clé, Bouclier) passent au **gris métallisé monochrome uniforme (`#B4B4C8`)**, les parenthèses descriptives `(LDC ...)`, `(SAT)`, `(Équipe ...)` sont supprimées sur 100 % des chaînes, et **Chromecast** est intégré directement dans l'interface Web (`ios.html` & `index.html`).
* **Fix Guide Matchs Sport 14j (ESPN parallèle + secours TheSportsDB) :** correction du moteur qui restait à 0 match — les matchs LDC, Europa, Conference, Ligue 1, Premier League, LaLiga, Serie A, Bundesliga, Liga Portugal et NHL chargent en ~1,5 s automatiquement au démarrage et sur `Actualiser`.
* **Fix Mini-PiP → PiP Système & Web App adaptative :** passer du Mini-Lecteur intégré vers le PiP extérieur affiche désormais la vidéo immédiatement sans écran noir ; la Web App fusionne tous les doublons (`TF1`, `M6`, `beIN`, `RMC`, `NHL`, `user_sync`, M3U externes) avec choix de flux sans jamais ouvrir automatiquement `myTF1`.
* **Playlists M3U externes auto-rafraîchies (`⚙️ Réglages`) :** colle tes URLs `.m3u` / `.m3u8` (1 par ligne) → rechargement automatique à chaque démarrage + bouton **Rafraîchir M3U** manuel + fusion en **priorité #1 (`HLS #1`)** dans les cartes existantes sans doublon + synchronisation cloud vers la TV.
* **Scan automatique toutes les 6 heures (`0 */6 * * *`) :** GitHub Actions scanne TDTChannels, M3UPT, Schumijo FR, Free-TV (ES/PT/FR/UK/DE/IT/CH/BE/CA/US) et IPTV-org (11 pays + Sport), vérifie chaque flux HLS en parallèle et trie les liens actifs en tête **avant** le site officiel.
* **Regroupement intelligent des doublons :** toutes les variantes d'une même chaîne (`TF1 HD`, `TF1 1080p`, `M6`, `Sport TV 1–5`, `beIN SPORTS 1–3`, `RMC Sport 1–3`, `RTS 2`, `RTBF`, `ZDF`…) sont réunies sur **une seule carte propre** avec le meilleur lien direct en `#1`.
* **Séparation stricte Sport RU :** les flux russes/cyrilliques (`Match!`, domaines `.ru`, titres cyrilliques) sont automatiquement isolés pour ne jamais se mélanger avec `Sport TV Portugal` ou les chaînes FR.
* **Zéro faux YouTube Live :** l'option `YouTube Live` n'apparaît que si un vrai direct YouTube actif (`is_live: true`) est détecté.

---

## 7. Traduction & Doublage Vocal IA (Live Simultané, Éco Sous-titres, Anti-429 & 100 % Hors Ligne)

Accessible par le bouton **Trad IA** ou la touche **🟢 VERTE** sur TV (panneau à hauteur fixe, zéro tremblement).

| Mode | Fonctionnement | Consommation API | Usage idéal |
| :--- | :--- | :--- | :--- |
| **Sous-titres IA seuls (1 clic)** | Coupe la voix (0 TTS), quitte le WebSocket Live audio, affiche uniquement les sous-titres traduits (Studio IA 5s ou Whisper local) | **Économie maximale** *(ou 0 quota avec Whisper sur Ultime)* | Chaînes sans piste `CC` (ex. FIFA+) en lecture silencieuse |
| **Live Simultané** | WebSocket `gemini-4-live-translate` (trames 100 ms, voix clonée TV, reconnexion auto 60 min, garde-fou muet 15 s) | Clé gratuite Gemini | Matchs en direct & interviews avec doublage ultra-naturel |
| **Auto (Studio IA + CC)** | Audio IA par blocs (filtre stade 130 Hz + rotation **Anti-429** sur 8 modèles Gemini) + secours `CC` | Clé gratuite Gemini | Usage quotidien polyvalent sur TV & mobile |
| **100 % Hors ligne** *(Ultime)* | **Whisper Base / Tiny** ou **Zipformer EN** (anti-hallucinations + nettoyage auto ~540 Mo de doublons `.onnx`) → **Neural Gratuit / ML Kit** → **Voix Piper (`Jessica`, `Pierre`) & `Kokoro v1.0`** (`sherpa-onnx-v1.12.14`) | **0 quota · illimité** | Smartphone puissant hors quota |
| **Sous-titres (`CC`)** | Traduit les pistes `CC` natives via Neural Gratuit / ML Kit | **Aucun compte** | Chaînes avec pistes `CC` intégrées |

* **Anti-gaspillage automatique :** l'écoute IA se met en pause toute seule quand la vidéo est en pause ou lorsque voix + sous-titres traduits sont tous les deux coupés, avec **compteur de requêtes API en direct**.

---

## 8. Sous-titres natifs `CC` (OFF par défaut) & Audio vocal 48 kHz sans grésillement

* **Désactivés par défaut :** ni `CC` ni `Afficher les sous-titres traduits` ne sont cochés d'office au lancement d'une chaîne.
* **Bouton `CC` natif réparé :** active `SubtitleView` ExoPlayer stylisé (WebVTT, CEA-608/708, DVB, Télétexte) et t'informe immédiatement si la chaîne ne diffuse aucune piste `CC`.
* **Audio vocal 48 000 Hz natif Android TV :** conversion propre 48 kHz AudioFlinger + fondu cosinus entrée/sortie + 320–380 ms de silence pur avant mise en pause de `AudioTrack` → **zéro grésillement et zéro fin de phrase coupée** sur Android TV (Hisense, Sony, Mi Box).
* **Capture audio PCM forcée sur Android TV :** désactivation du passthrough Dolby `AudioCapabilitiesReceiver` afin que les pistes AC-3 / E-AC-3 (ex. NHL Network) soient toujours captées par la traduction IA.

---

## 9. Triple Moteur Vidéo, Résolveur Direct Temps Réel & Multi-Vue 2 Chaînes

* **Triple Moteur (`TripleEnginePlayer.kt`) :** ExoPlayer HLS/DASH (4K/1080p/720p, auto-reconnect, garde-fou anti-gel 9 s), YouTube Live natif et Navigateur Web officiel avec AdBlock + `P+/P-`.
* **Résolveur Temps Réel côté appareil (`LiveStreamResolver.kt`) :** extrait un `.m3u8` frais avec ton IP directe pour **RTP (1/2/3/INT/Açores/Madeira)**, **Aragón TV**, **Telemadrid INT**, **Andalucía TV** *(sans Canal Sur 2)*, **TVI**, **CNN Portugal**, **Porto Canal**, **Gol Play** et **Sport en France**.
* **Multi-Vue 2 chaînes :** regarde 2 matchs simultanément avec bascule **Son A ↔ Son B** en 1 clic.

---

## 10. Replays Natifs, Téléchargement Hors Ligne, YouTube Sans Pub & 24 Comptes Diffuseurs

* **Onglet Replay :** hubs dédiés par chaîne/pays, navigateur sans pub et **téléchargement hors ligne** (`OfflineReplayManager.kt`).
* **YouTube TV Sans Pub (`YouTubeTvScreen.kt`) :** touche **🔵 BLEUE** à l'accueil — blocage pubs + saut automatique **SponsorBlock**.
* **24 Comptes Diffuseurs (`BroadcasterAccountsManager.kt`) :** icône Clé en haut — mémorisation locale sécurisée de tes identifiants gratuits (TF1+, M6+, France.tv, Arte, RTVE Play, Atresplayer, Canal Sur Más, RTP Play, Opto SIC, TVI Player, RTS, RTBF Auvio, DAZN…).

---

## 11. Mode Simple (Maman), Commande Vocale TV & Favoris Persistants

* **Mode Simple (Maman) :** touche **🟡 JAUNE** à l'accueil (ou `Réglages → Mode Simple`) — grandes cartes lisibles, favoris toujours épinglés en haut, lecteur épuré et retour exact sur la chaîne quittée.
* **Commande Vocale native (`VoiceSearchOverlay.kt`) :** micro animé, transcription temps réel, raccourcis directs et bascule clavier TV.

---

## 12. Auto-VPN, Sync GitHub (`Chaînes + Dumps` vs `Dumps seuls`), Dump TV, Dépôt Privé & Tesla 15"

* **Auto-VPN WireGuard intégré (`AutoVpnManager.kt`) :** profils `.conf` par pays (ES/PT/CH/BE/UK/DE/IE/IT) + FastestVPN/OpenVPN avec activation et coupure automatiques selon la chaîne.
* **Choix fin du Token GitHub (PAT) dans `⚙️ Réglages → Sync GitHub` :**
  * **`☁️ Chaînes + Dumps` :** synchronise favoris, chaînes perso, ordre, URLs M3U externes et Dumps Logs sur tous tes écrans.
  * **`🩺 Dumps seuls` :** garde tes chaînes et favoris **100 % locaux** sur cet appareil ; le PAT sert uniquement aux Dumps Logs et aux mises à jour/catalogue privé.
* **Dump Logs TV → GitHub en 1 clic :** dans `⚙️ Réglages` ou `Trad IA` → **`🩺 Dump Logs`** → **`☁️ Envoyer GitHub`** depuis ta TV (commit `sync:` sans build APK), puis **`📥 Lire GitHub`** → **`📋 Copier`** sur ton téléphone.
* **Passer le dépôt en Privé (sans coupure) :**
  * **Android & Android TV :** saisis ton PAT (*Read-only* pour les proches, *Read & write* pour toi) dans `⚙️ Réglages → Sync GitHub` — `CatalogRepository` et `AppUpdater` authentifient automatiquement le catalogue et le téléchargement des APK privés.
  * **iPhone, iPad, Web & Tesla :** connecte gratuitement **Cloudflare Pages** à ton dépôt privé `SupperFredo/BurraTV` (dossier publié : `docs`), puis entre ton PAT lecture seule via le bouton **Privé** dans `ios.html`.

---

## 13. Architecture 100 % Autonome (`latest.zip`), Double Build & Mise à jour OTA

Une fois le workflow universel `.github/workflows/build-apk.yml` en place sur `SupperFredo/BurraTV` *(avec `debug_keystore.zip` conservé)*, **chaque future mise à jour ne nécessite qu'un seul transfert : remplacer `latest.zip` à la racine du dépôt**.

GitHub Actions exécute tout automatiquement :
1. **Job 1 (`update-catalog`, aussi lancé toutes les 6h) :** extrait ce **`README.md`**, **`docs/`** et **`core/`** en préservant **`docs/data/user_sync.json`** et **`docs/data/last_dump.txt`**, scanne les flux + les matchs 7 jours et publie le catalogue + le README.
2. **Job 2 (`build-apk`, ignoré sur cron 6h et commits `sync:`) :** détecte la version dans `latest.zip`, compile en parallèle l'**Édition Ultime** (`assembleFullDebug`) et l'**Édition Light** (`assembleLightDebug`), génère les notes depuis `RELEASE_NOTES.md` avec les poids exacts en Mo et publie la release **Latest**.
3. **Mise à jour OTA dans BurraTV :** `⚙️ Réglages → Vérifier mise à jour GitHub` (compatible dépôt public et privé).
