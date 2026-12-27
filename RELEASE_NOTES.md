## BurraTV v{{VERSION}} — Double Édition (Ultime + Light) · iPhone/iPad · Guide Matchs 7j

### Quelle version choisir ?

| Caractéristique | **Ultime** (`BurraTV-latest.apk`) | **Light** (`BurraTV-light-latest.apk`) | **iPhone / iPad** |
| :--- | :---: | :---: | :---: |
| **Poids / Accès** | **~{{FULL_MB}} Mo** *(ARM32+ARM64)* | **~{{LIGHT_MB}} Mo** *(ultra-léger)* | [**Ouvrir `ios.html`**](https://SupperFredo.github.io/BurraTV/ios.html) |
| **Appareils conseillés** | Smartphones & TV Sony | **TV Hisense / Mi Box 3** & mobiles légers | **Tous iPhone & iPad (AirPlay + PiP)** |
| **Guide Matchs 7j (LDC, Europa, Foot EU, NHL) + Renvoi direct vers chaînes** | ✅ | ✅ | ✅ |
| **1×clic instantané · Retour 2 temps · P+/P- dans Web · PiP immédiat** | ✅ | ✅ | ✅ |
| **Regroupement doublons + Séparation Sport RU + Zéro faux YouTube Live** | ✅ | ✅ | ✅ |
| **Compatible Dépôt GitHub Privé (PAT)** | ✅ | ✅ | ✅ |
| **Packs hors ligne (ML Kit + Piper Jessica/Pierre & Kokoro + ASR Whisper)** | ✅ | ❌ *(exclus)* | ❌ |

### Nouveautés majeures v{{VERSION}}
- **Backup `.zip` 100 % fonctionnel sur Android TV (`BackupManager.kt`, `MainActivity.kt`, `BurraApp.kt`)** : sauvegarde locale directe (`Placement` ou `Complet`) dans `BurraTV_Backups` + liste intégrée des sauvegardes locales restaurables en 1 clic au D-Pad + garde `resolveActivity` (zéro message « Aucune application disponible » sur Sony/Hisense).
- **Zéro ouverture de site Web sans accord + réglage dédié** : nouveau réglage **`Ouverture auto des sites Web`** (désactivé par défaut) dans **Réglages** (Android, Android TV & Web). S'il n'y a pas de flux direct actif, le lecteur demande toujours confirmation (`Ouvrir le site Web`, `+ Ajouter un lien` ou `Retour`) au lieu de renvoyer vers une page web.
- **Focus TV haute visibilité dans `Diagnostic & Logs` et `Backup`** : tous les boutons (`Envoyer GitHub`, `Lire GitHub`, `Copier`, `Refaire`, `Fermer`) utilisent désormais `TvFocusDialogButton` / `TvFocusTextButton` avec bordure blanche nette `2,5 dp`.
- **Telemadrid INT & Aragón TV INT réparées** : suppression des en-têtes `Origin/Referer` bloquants sur `netplus.ch`, `aranova.es` et `live.telemadrid.cross-media.es` + résolveur temps réel multi-sources (`iptv-org` ES + `Free-TV` Spain + pages officielles).
- **Canal+ Foot de retour dans Guide → Matchs Sports** : fiche `foot_canal_foot` ajoutée et liaison dynamique de toute chaîne `Canal+ Foot` (catalogue ou M3U perso) sur LDC, Europa, Conférence, Premier League et Ligue 1.
- **Élimination des gels GC 21 Mo / 1,2 s à chaque action (`BurraViewModel.kt`)** : remplacement des 5 propriétés `by lazy` de `BurraUiState` par un snapshot `DerivedChannelsSnapshot` mis en cache avec 8 `Regex` précompilées — changer de chaîne, changer de flux, afficher `720p` ou revenir à l'accueil consomme **0 octet** et **< 1 ms**.
- **Démarrage éclair Android TV (`CatalogRepository.kt`)** : cache disque intelligent (TTL 4 h évitant le re-téléchargement/parsing de 1,5 Mo de JSON à chaque lancement) + pré-calcul hors thread principal (`Dispatchers.Default`) + `android:largeHeap="true"`.
- **Contrôle total du changement de flux (Auto / Manuel + Délai configurable) & HLS prioritaire** : choix **Automatique / Manuel** dans **Réglages** et directement dans le lecteur (`Flux Auto 20s` / `Flux Manuel`), délai réglable (**15s · 20s · 30s · 45s**, +10 s de grâce sur le lien **`Défaut ★`**), les flux **HLS passent toujours avant `Live #1`**, et récupération transparente (3 essais) sur les coupures audio `UnexpectedDiscontinuityException` (Sony Android 9).
- **Focus Android TV haute visibilité (`BurraApp.kt`)** : nouveaux composants `TvFocusToggleRow`, `TvFocusDialogButton` et `TvFocusTextButton` avec contour blanc net de `2,5 dp` et fond contrasté sur chaque option dans Réglages et dialogues.
- **Aragón TV INT réparée** : flux officiel CARTV/Aranova HLS #1 + miroir international HLS #2 intégrés et débloqués.
- **Build Release natif (`build-apk.yml`)** : compilation `assembleFullRelease` + `assembleLightRelease` signée avec le même `debug.keystore` (100 % compatible OTA, 3×–5× plus rapide sur Android TV grâce à la compilation AOT ART sans overhead Debug/JDWP).
- **Fix critique boutons chiffres `0–9` & Pavé numérique `123` (zéro plantage + affichage clair)** :
  - Extraction des chiffres tapés hors de `BurraUiState` dans un `StateFlow<TypedDigitsState>` dédié (évite de reconstruire le cache de 1 787 chaînes sur le thread principal à chaque chiffre tapé, qui faisait planter Android TV).
  - Interception native des touches `0–9` et `NUMPAD 0–9` dans `MainActivity.dispatchKeyEvent` (fonctionne sur Accueil, Mode Simple, ExoPlayer et WebView, sans jamais voler les chiffres dans la recherche ou les dialogues).
  - Nouvel OSD flottant **`FloatingDigitZapOverlay`** (`zIndex(50f)`) affichant immédiatement `#numéro`, logo et nom de la chaîne au-dessus de la vidéo, compatible **4 chiffres** (`1` à `1787+`), validation instantanée `OK`, effacement `DEL` et annulation `Retour`.
  - Pavé numérique `123` refondu (4 chiffres, aperçu logo + nom, bouton `Fermer` corrigé, support touches physiques `0–9`).
- **Ajout multi-liens sur chaque chaîne déjà présente (`+ Lien`) sur Android, Android TV, Web/iOS & Tesla** : ajoute un ou plusieurs flux `.m3u8` / `.mpd` (1 par ligne) sur n'importe quelle chaîne existante sans jamais écraser ses liens officiels, choisis ton lien **`Défaut ★`** directement depuis l'éditeur ou le lecteur, et supprime tes liens perso en 1 clic (100 % synchronisé GitHub + Backup `.zip`).
- **Fix définitif fusion `TF1` (HLS en 1er + Web en secours) & isolation `Extremadura TV`** : `build_catalog.py`, `BurraViewModel.kt` et la Web App fusionnent désormais les flux HLS `TF1` (France / Suisse / Belgique) dans l'unique carte **`TF1`** avant le lien Web, sans doublon.
- **Choix du lien par défaut par chaîne (`Défaut ★`) sur Android, Android TV, Web/iOS & Tesla** : clique sur **`Défaut`** dans la barre du lecteur pour épingler ton lien préféré (`HLS #1`, `HLS #2`, `HLS #3`, `YouTube` ou `Web`) en **source #1** (sauvegardé localement, synchronisé GitHub et inclus dans le Backup `.zip`).
- **TF1 unifiée (HLS en 1er + Web en secours)** : fusion automatique de tous les flux HLS TF1 (`TF1`, `TF1 HD`, `TF1 Suisse`, `TF1 Belgique`) dans l'unique carte **`TF1`**, avec les flux directs HLS toujours prioritaires avant le site Web.
- **Extremadura TV nettoyée** : exclusion stricte des flux SAT / jeunesse / radio pour ne garder que le vrai direct **`Canal Extremadura`** sans mélanger plusieurs flux différents.
- **Fix critique bascule auto `HS` toutes les 8–10s (`TripleEnginePlayer.kt`)** : correction de la référence d'état `hasRenderedReady` sur l'instance `ExoPlayer` persistante + double vérification `exoPlayer.isPlaying` / `onRenderedFirstFrame()` et garde-fou passé à 12 s.
- **Extremadura TV** : flux officiel principal `hlstv.canalextremadura.es` placé en source #1.
- **Dialogue Diagnostic & Logs** : titre et badge `v15.3.0` sur une ligne propre, zéro emoji résiduel.
- **Zapping & ouverture de chaîne ultra-rapides sur Android TV (Hisense / Sony) & Mobile (`TripleEnginePlayer.kt`)** :
  - **Instance ExoPlayer persistante** : réutilise le même lecteur et le même décodeur matériel `MediaCodec` lors des changements de chaîne au lieu de tout détruire et recréer à chaque zapping.
  - **Démarrage image en 0,5 s (`DefaultLoadControl`)** : `bufferForPlaybackMs = 500 ms` (vs 2 500 ms par défaut) et `maxBufferMs = 12 s` (vs 50 s → **4× moins de RAM**), délais réseau raccourcis (`6s/12s`) et `setEnableDecoderFallback(true)`.
- **Fix lenteur & plantages Android TV 2 Go RAM (Sony BRAVIA / Hisense / Mi Box)** :
  - **100 % JIT natif sur Android 9** : découpage de `BurraApp()` (ex-19 872 instructions dépassant la limite ART) en `BurraApp()` + `BurraDialogsHost` composé uniquement à la demande.
  - **Zéro tempête GC au démarrage (-95 % RAM)** : suppression des ~300 000 allocations `SimpleDateFormat` dans le parseur EPG XMLTV, parsing EPG séquentiel (1 fichier à la fois), chargement paresseux des onglets **Guide** et **Replay** (démarrage instantané), dégradés statiques et cache logos Coil `RGB_565` (8 % RAM sur TV).
- **Backup `.zip` (Placement ou Complet) & Google Drive (`BackupManager.kt`)** : sauvegarde le placement exact de toutes tes chaînes **ou** l'intégralité de l'application en `.zip` directement vers **Google Drive** / stockage local, puis restaure en 1 clic sur tous tes appareils.
- **Manuel intégré Android TV & Mobile (bouton `Manuel`)** : explications claires en 5 onglets navigables à la télécommande (*Télécommande*, *Organiser & ★*, *Guide & Matchs*, *Trad IA & Son*, *Backup & Drive*).
- **Favoris toujours en 1er avec étoile grise (`#B4B4C8`) partout** : favoris épinglés en tête et réorganisables entre eux, étoile grise cliquable dans le Tiroir `Chaînes`, 100 % des icônes en gris monochrome uniforme (lecteur, navigateur Web TV, réglages, Web/iOS, Tesla) + bouton **`Recharger`** le flux en 1 clic.
- **Séparation stricte `M6` / `W9` & Chaînes PT / ES / Sport étranger enrichies** : `W9` 100 % séparée de `M6` + nouvelles chaînes portugaises, espagnoles et sportives étrangères en clair (`RTP Memória`, `Euronews PT`, `ARTV`, `La 2`, `Antena 3`, `laSexta`, `beIN SPORTS XTRA`, `ARD Das Erste`, `RAI Sport`, `SRF zwei`, `RSI La 2`, `ServusTV`).
- **Scores Sportifs Vraiment en Direct (style FNL-TV) & Auto-refresh 30s** :
  - **Fix scores figés** : requêtes ESPN `FORCE_NETWORK` sans cache exécutées immédiatement dès l'ouverture de **Matchs Sports** + **rafraîchissement automatique toutes les 30 secondes** (Android, Android TV et Web).
  - **Cartes Matchs Pro** : logos officiels des équipes, score centré (`0 - 1` / `VS`), statut exact (`EN DIRECT · HT`, `67'`, `2nd 14:20`), **11 filtres compétitions** (`LDC`, `Europa`, `Conférence`, `Ligue 1`, `LaLiga`, `Premier L.`, `Serie A`, `Bundesliga`, `Liga PT`, `NHL`), chaînes en 1 clic et bouton **`Rappel`**.
  - **Rechargement manuel complet** : bouton dédié pour recharger les **scores en direct** ET bouton **`Recharger EPG`** pour les guides TV (`En cours`, `Ce soir 20h+`, `Demain`), plus le bouton `↻` en haut qui recharge tout.
- **Finition OLED sans cadres parasites sur Android TV & Mobile** : suppression des bordures blanches autour des cartes, pilules, icônes, en-tête et tiroir non sélectionnés + retrait du zoom `.scale()` qui rognait le cadre de focus rouge/blanc sur les bords des grilles.
- **Étoile grise monochrome (`#B4B4C8`) partout à la place des cœurs** : désormais visible sur **toutes les cartes favorites Android TV**, dans le lecteur plein écran, le Tiroir `Chaînes`, le Mode Simple et la Web App (`ios.html` & `index.html`).
- **Refonte complète du mode `Organiser` (remplace `Déplacer`) sur Mobile, Android TV & Web** :
  - **Fix critique du déplacement** : `orderedChannels` respecte désormais strictement `customOrder` et synchronise l'ordre des favoris, débloquant immédiatement le déplacement sur **toutes** les chaînes (favoris et `#1` compris).
  - **Mobile / Pliable** : badge `#N` propre en haut à droite + 4 boutons vectoriels pleine largeur (`◀`, `▶`, `#1`, crayon `Modifier` — zéro texte coupé) + déplacement rapide en 2 touches.
  - **Android TV** : 1 focus propre par carte (`OK` saisir, flèches `◀ ▶ ▲ ▼` déplacer par case/ligne avec auto-scroll, `OK` poser, `🟡 Jaune` modifier, `🔴 Rouge` `#1`, `Retour` quitter).
  - **Web / iPhone / iPad** : mode **`Organiser`** intégré dans `ios.html` & `index.html`.
- **Fix définitif cache Web (`docs/sw.js` Network-First)** : purge automatique des anciens caches bloqués (`burratv-pwa-v5`) pour afficher immédiatement la toute dernière version sur iPhone, iPad, Chrome et Tesla.
- **Proxy HLS Cloudflare Worker (`cloudflare/cloudflare_hls_proxy.js`) + Auto-bascule Web/Tesla** : débloque les flux CORS et HTTP sur navigateur (100 000 req/jour gratuites) et autorise la capture audio IA.
- **Traduction IA en direct sur Web Apps & Tesla (`docs/burra_web_ai.js`)** : bouton **`Trad IA`** avec ta clé Gemini gratuite, sous-titres IA traduits sur la vidéo (mode **Éco API**) ou **Sous-titres + Voix doublée Web Speech gratuite**.
- **100 % Icônes Modernes Gris Monochrome (`#B4B4C8`) partout** : correction définitive du double cadenas dans le lecteur, harmonisation de tous les icônes Android/TV (barre haute, lecteur, cartes, YouTube TV, recherche vocale), refonte complète des **Réglages** et modernisation de **Tesla 15" (`tesla.html`)** avec icônes SVG épurées, nouveau logo sans cercles et fond vidéo noir OLED.
- **Démarrage vidéo automatique sur la Web App (`ios.html` & `index.html`)** : lance automatiquement la **dernière chaîne regardée** (ou le premier favori/flux HLS direct) dès l'ouverture de la page, avec fond noir propre et pastille **`Activer le son`** en 1 clic si Chrome/Safari démarre en muet.
- **Restauration de `NHL Network`** : fiche prioritaire dédiée (`nhl_network`) séparée de `DAZN NHL` et associée en #1 au guide **Matchs NHL**.
- **Tiroir de Zapping Rapide (`Chaînes`) sans couper la vidéo** : nouveau bouton **`Chaînes`** dans l'OSD plein écran (et touche **`◀ Gauche`** sur TV quand la barre est masquée) ouvrant un panneau latéral translucide 60 FPS avec recherche instantanée, filtres **Favoris / Sport / FR / ES / PT**, logos et numéros pour zapper en 1 clic — disponible sur Android, Android TV et Web App (`ios.html` / `index.html`).
- **Bouton rapide `Muet` / `Son`** dans la barre du lecteur avec icônes gris monochrome modernes (`#B4B4C8`).
- **Icônes modernes gris monochrome partout + Chromecast Web** : refonte complète des icônes Android & Web (AirPlay, Chromecast, PiP, Micro, IA, Clé, Réglages) dans un gris uniforme `#B4B4C8` et intégration native de Chromecast dans la Web App adaptative (`ios.html` & `index.html`).
- **Noms de chaînes épurés (zéro parenthèse)** : suppression de tous les textes entre parenthèses `(LDC ...)`, `(Équipe ...)`, `(SAT)` sur Android, TV et Web.
- **Fix Guide Matchs Sport (14j)** : moteur parallèle bi-source **ESPN + TheSportsDB** sans pollution d'URL (affiche instantanément LDC, Europa, Foot EU et NHL).
- **Fix Mini-PiP → PiP Extérieur** : redimensionnement plein écran propre avant transition PiP (zéro écran noir).
- **Web App adaptative + Regroupement TF1 / M3U sans ouverture forcée** : fusionne `user_sync.json` (`channel_overrides`, `custom_channels`, `external_m3u_urls`) et regroupe les flux identiques (ex. les 3 flux TF1) avec sélection directe sans ouvrir `myTF1` automatiquement.
- **Playlists M3U externes auto-rafraîchies (Réglages)** : ajoute tes URLs `.m3u` / `.m3u8` (1 par ligne) ; rechargées automatiquement au démarrage et fusionnées en **priorité #1 (`HLS #1`)** directement dans tes cartes existantes sans doublon (avec synchronisation multi-appareils).
- **Fix compilation `TvCursorWebBrowser.kt`** : ajout de l'import Compose `width` pour les boutons `P-` / `P+` du navigateur intégré.
- **Guide Matchs Sport 7 jours (`Guide → Matchs 7j`)** : calendrier automatique LDC, Europa League, Conference League, Ligue 1, Premier League, LaLiga, Serie A, Bundesliga, Liga Portugal et NHL avec renvoi direct vers les chaînes fonctionnelles + actualisation manuelle.
- **Icônes nouvelle génération partout** : suppression des flammes et anciens emojis au profit d'icônes vectorielles Material3 (Android/TV) et SVG minimalistes (Web/iOS).
- **1×clic instantané (`Trad IA`, `CC`, tous boutons)** : suppression de 19 doublons `.focusable() + .clickable()` + libellé fixe `Trad IA · ON`.
- **Touche RETOUR en 2 temps & P+/P- dans les chaînes Site Web** : 1er Retour masque la barre horizontale, 2e Retour quitte la vidéo ; `P+`/`P-` fonctionnent même en plein écran WebView.
- **PiP instantané sans attente + Web PiP + Raccourci iPhone/iPad/Android** : vidéo pure dès l'image 0 (`onPictureInPictureModeChanged` + `setSeamlessResizeEnabled`), Web App dédiée `docs/ios.html` avec raccourci écran d'accueil, AirPlay, PiP et mode Dépôt Privé.
- **Regroupement chaînes + Séparation Sport RU + Zéro faux YouTube Live** : 14 nouvelles playlists quotidiennes, fusion des doublons avec liens fonctionnels en #1, séparation stricte des flux russes/cyrilliques et retrait des faux `YouTube Live`.
