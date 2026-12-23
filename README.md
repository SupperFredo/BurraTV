# 📺 BurraTV — TV Espagnole Complète (Sony Android TV + Mobile + Chromecast + Web PWA + M3U)

**BurraTV** est une suite complète, autonome et auto-actualisée pour regarder **toutes les chaînes de télévision espagnoles depuis la France**, avec **Extremadura TV**, **TV Galicia (HLS + YouTube Live 24/7)** et **Andalucía TV (Canal Sur)** épinglées en positions **#1, #2 et #3**.

Conçue pour être **déployée et compilée à 100 % depuis GitHub** (même directement depuis un smartphone, sans Android Studio ni PC), avec **4 fichiers séparés** :
1. **`latest.zip`** — Le code source complet (`android/`, `core/`, `docs/`), décompressé automatiquement par GitHub Actions.
2. **`.github/workflows/build-apk.yml`** — Le workflow unique qui met à jour les chaînes toutes les 6h, publie le site Web/M3U et compile l'APK universel.
3. **`debug.keystore`** — La clé de signature persistante séparée (pour mettre à jour BurraTV sans jamais désinstaller).
4. **`README.md`** — Cette documentation complète avec table des matières.

---

## 📑 Table des matières

1. [Vue d'ensemble & Architecture](#1-vue-densemble--architecture)
2. [Chaînes prioritaires & Disponibilité en France](#2-chaînes-prioritaires--disponibilité-en-france)
3. [Mise en place sur GitHub avec les 4 fichiers (2 minutes)](#3-mise-en-place-sur-github-avec-les-4-fichiers-2-minutes)
4. [Lancer la compilation dans GitHub Actions](#4-lancer-la-compilation-dans-github-actions)
5. [Installer BurraTV sur ta Sony Bravia KD-70XF8305](#5-installer-burratv-sur-ta-sony-bravia-kd-70xf8305)
6. [Raccourcis de la télécommande Sony](#6-raccourcis-de-la-télécommande-sony)
7. [Installer sur Smartphone Android & Utiliser Chromecast](#7-installer-sur-smartphone-android--utiliser-chromecast)
8. [Utiliser la 2ᵉ solution : BurraTV Web (PWA) & Playlist M3U](#8-utiliser-la-2e-solution--burratv-web-pwa--playlist-m3u)
9. [Structure du dépôt GitHub & contenu de `latest.zip`](#9-structure-du-dépôt-github--contenu-de-latestzip)
10. [Fonctionnement du `debug.keystore` séparé](#10-fonctionnement-du-debugkeystore-séparé)
11. [Personnalisation (ajouter/épingler des chaînes)](#11-personnalisation-ajouterépingler-des-chaînes)
12. [Dépannage & FAQ](#12-dépannage--faq)

---

## 1. Vue d'ensemble & Architecture

BurraTV résout le problème numéro un des applications TV gratuites (les liens `.m3u8` qui expirent) grâce à un **agrégateur automatique toutes les 6 heures** couplé à un **triple moteur de lecture** :

```text
  [Dépôt GitHub BurraTV : 4 fichiers de départ]
  ├── latest.zip                      (code source Android + Core + Web PWA)
  ├── debug.keystore                  (signature persistante séparée)
  ├── README.md                       (documentation)
  └── .github/workflows/build-apk.yml (tout-en-un : Cron 6h + Build APK)
                    │
                    ▼  GitHub Actions (automatique)
  ┌────────────────────────────────────────────────────────────────────┐
  │ JOB 1 (toutes les 6h + à chaque push) :                            │
  │  TDTChannels + Free-TV/IPTV + IPTV-org ES + YouTube Live 24/7      │
  │   → Publie docs/ (Web PWA + burratv_catalog.json + burratv.m3u)    │
  ├────────────────────────────────────────────────────────────────────┤
  │ JOB 2 (au lancement ou mise à jour de latest.zip) :                │
  │  Dézippe latest.zip + injecte debug.keystore + compile Gradle      │
  │   → Publie BurraTV-latest.apk (Artifact + GitHub Release)          │
  └────────────────────────────────────────────────────────────────────┘
```

### Triple moteur de lecture avec bascule automatique
Si un flux coupe ou renvoie une erreur, **BurraTV bascule automatiquement** sur la source suivante :
1. **Moteur 1 — Media3 / ExoPlayer (HLS & DASH)** : accélération matérielle fluide sur la Sony Bravia 70", zapping rapide.
2. **Moteur 2 — YouTube Live natif (`android-youtube-player 13.0.0`)** : lecture intégrée des directs YouTube 24/7 officiels (dont **TV Galicia `@TVG`**, **Andalucía TV `@canalsur`**, **Canal Extremadura**, **Canal 24 Horas**).
3. **Moteur 3 — WebView officielle** : ouvre directement le lecteur web officiel de la chaîne (`canalextremadura.es`, `agalega.gal`, `canalsur.es`, `rtve.es`…) en ultime secours.

---

## 2. Chaînes prioritaires & Disponibilité en France

| Position | Chaîne | Flux intégrés | Marche en France |
| :---: | :--- | :--- | :---: |
| **#1** | **Extremadura TV (SAT)** | HLS multi-miroirs + YouTube `@CanalExtremadura` + Web officiel | ✅ 100 % |
| **#2** | **TV Galicia (TVG Europa)** | HLS Flumotion + **YouTube Live 24/7 `@TVG`** (Radio Galega filtrée) + Web `agalega.gal` | ✅ 100 % |
| **#3** | **Andalucía TV (Canal Sur)** | HLS Shooowit / StreamSeguro + **YouTube Live `@canalsur`** + Web `canalsur.es` | ✅ 100 % |
| **#4** | **Canal 24 Horas (RTVE)** | HLS RTVE + YouTube Live `@RTVENoticias` + Web officiel | ✅ 100 % |
| **#5 à #11** | **Telemadrid INT, Aragón TV INT, TV3 CAT, ETB Basque, TV Canaria NET, IB3 Global, À Punt Global** | HLS internationaux + Web officiels | ✅ 100 % |
| **Catalogue complet** | **+150 chaînes TDT espagnoles** (locales, infos, sports, jeunesse) | Fusion auto TDTChannels + Free-TV + IPTV-org | ✅ Filtre `🇫🇷 Direct FR` |
| **Nationales TDT** | **La 1, La 2, Antena 3, Cuatro, Telecinco, La Sexta, Neox, Nova, DMAX…** | Incluses dans le catalogue avec badge `IP ES` | ⚠️ Nécessite VPN/IP ES |

> **Filtre intelligent :** Le bouton **`🇫🇷 Direct FR`** (activé par défaut) masque les chaînes nationales géobloquées pour ne garder que ce qui démarre instantanément depuis la France. Un simple clic affiche tout le catalogue espagnol si tu utilises un VPN Espagne.

---

## 3. Mise en place sur GitHub avec les 4 fichiers (2 minutes)

Aucune décompression locale nécessaire — tu peux tout faire directement depuis l'interface web/mobile de GitHub :

1. **Crée un dépôt public** sur GitHub nommé **`BurraTV`**.
2. **Téléverse ces 3 fichiers directement à la racine du dépôt** (*Add file → Upload files*) :
   * `latest.zip`
   * `debug.keystore`
   * `README.md`
3. **Ajoute le fichier workflow** (*Add file → Create new file* ou *Upload files*) au chemin exact :
   * `.github/workflows/build-apk.yml`
4. **Active les permissions d'écriture pour Actions** :
   * Va dans **Settings → Actions → General → Workflow permissions**.
   * Coche **Read and write permissions** puis clique sur **Save**.
5. **Active GitHub Pages** (pour la Web App PWA et le lien M3U8) :
   * Va dans **Settings → Pages**.
   * **Source** : `Deploy from a branch` → branche **`main`**, dossier **`/docs`** → **Save**.
   *(Le dossier `/docs` sera créé automatiquement par le premier lancement de l'Action GitHub !)*

---

## 4. Lancer la compilation dans GitHub Actions

1. Va dans l'onglet **Actions** de ton dépôt GitHub.
2. Sélectionne **`BurraTV — Build APK & Auto-Update Chaînes`**.
3. Clique sur **Run workflow** et laisse le mode sur **`all`** (par défaut) → **Run workflow**.
4. En ~4 minutes, le workflow fait tout automatiquement :
   * **Job 1 (~30 s)** : extrait `core/` et `docs/` de `latest.zip`, récupère toutes les chaînes espagnoles + YouTube Live, génère `docs/burratv.m3u` et pousse sur `main` (GitHub Pages devient actif).
   * **Job 2 (~3-4 min)** : extrait `android/` de `latest.zip`, utilise ton `debug.keystore` séparé, injecte automatiquement ton URL GitHub Pages dans l'app, compile l'APK universel et publie :
     * L'**Artifact** `BurraTV-Universal-APK` (en bas de la page du run).
     * La **GitHub Release `latest`** avec téléchargement direct :
       ```text
       https://github.com/<TON_PSEUDO>/BurraTV/releases/latest/download/BurraTV-latest.apk
       ```

> **Options du bouton Run workflow :**
> - `all` : met à jour les chaînes + compile un nouvel APK (par défaut).
> - `apk_only` : recompile uniquement l'APK.
> - `catalog_only` : rafraîchit uniquement la liste des chaînes et le fichier `burratv.m3u` (30 s).

---

## 5. Installer BurraTV sur ta Sony Bravia KD-70XF8305

L'APK est compilé en **universel (`armeabi-v7a` + `arm64-v8a`, `minSdk = 24`)**, parfaitement compatible avec l'architecture 32-bit de la **Sony Bravia KD-70XF8305 (70")**.

### Méthode A — Via l'app « Downloader » (directement sur la TV)
1. Installe **Downloader by AFTVnews** depuis le Google Play Store de ta Sony TV.
2. Va dans **Paramètres → Sécurité et restrictions → Sources inconnues** → active **Downloader**.
3. Ouvre **Downloader**, entre l'adresse :
   ```text
   https://github.com/<TON_PSEUDO>/BurraTV/releases/latest/download/BurraTV-latest.apk
   ```
4. Clique sur **Go** → **Installer**.
5. **BurraTV** apparaît sur l'écran d'accueil de ta Sony Bravia avec sa bannière Android TV dédiée.

### Méthode B — Depuis ton smartphone via « Send Files to TV » (ou clé USB)
1. Télécharge `BurraTV-latest.apk` sur ton téléphone depuis l'onglet **Releases** de GitHub.
2. Envoie le fichier à ta Sony TV via **Send Files to TV** (ou sur une clé USB) et ouvre-le pour l'installer.

### Méthode C — Via ADB
```bash
adb connect <IP_DE_LA_SONY_TV>:5555
adb install -r BurraTV-latest.apk
```

---

## 6. Raccourcis de la télécommande Sony

| Touche télécommande Sony | Écran d'accueil (Grille) | Lecteur plein écran |
| :--- | :--- | :--- |
| **Flèches ▲ ▼ ◀ ▶** | Naviguer entre chaînes & catégories (contour rouge vif) | **▲ / ▼** : Zapper chaîne suivante / précédente |
| **CH+ / CH-** | — | Zapper chaîne suivante / précédente |
| **▶ (Droite)** ou **MENU** | Déplacement à droite | Changer de source (**HLS #1 → HLS #2 → YouTube Live → Web Officiel**) |
| **◀ (Gauche)** | Déplacement à gauche | Ajouter / retirer la chaîne des favoris |
| **OK / Centre** | Lancer la chaîne | Afficher / masquer le bandeau d'infos (EPG & sources) |
| **BACK (Retour)** | Retour / Quitter | Revenir à la grille des chaînes |

---

## 7. Installer sur Smartphone Android & Utiliser Chromecast

Le **même fichier `BurraTV-latest.apk`** détecte automatiquement le mode téléphone :
1. Installe `BurraTV-latest.apk` sur ton smartphone Android.
2. Connecte ton téléphone et ta **Sony Bravia KD-70XF8305** au même réseau Wi-Fi.
3. Appuie sur l'**icône Chromecast** en haut à droite de BurraTV et sélectionne ta TV Sony.
4. Choisis une chaîne (Extremadura TV, TV Galicia, Andalucía TV…) : le flux HLS est envoyé instantanément sur ta Sony TV via **Chromecast intégré** !
5. Tu peux aussi lancer le Cast depuis le lecteur plein écran avec le bouton **`📺 Caster`**.

---

## 8. Utiliser la 2ᵉ solution : BurraTV Web (PWA) & Playlist M3U

Dès que le workflow a tourné une fois et que GitHub Pages est activé sur `/docs` :

### A. BurraTV Web App / PWA (PC, Mobile, Tablette, Navigateur TV)
* **URL :** `https://<TON_PSEUDO>.github.io/BurraTV/`
* Lecteur complet **HLS.js + YouTube Live IFrame + Site Officiel** + **Chromecast Web (Chrome)** + bouton de copie du lien M3U.
* Installable comme une appli sur téléphone (*Menu Chrome → Ajouter à l'écran d'accueil*).

### B. Playlist M3U8 + Guide TV EPG (TiviMate, Kodi, Televizo, VLC)
* **URL Playlist M3U8 :**
  ```text
  https://<TON_PSEUDO>.github.io/BurraTV/burratv.m3u
  ```
* **URL Guide TV (EPG XMLTV) :**
  ```text
  https://www.tdtchannels.com/epg/TV.xml.gz
  ```
* Ajoute simplement l'URL M3U dans **TiviMate**, **Televizo** ou **Kodi** sur ta Sony TV : **Extremadura TV**, **TV Galicia** et **Andalucía TV** sont automatiquement placées tout en haut dans `⭐ Favoris BurraTV`.

---

## 9. Structure du dépôt GitHub & contenu de `latest.zip`

### Fichiers que tu déposes sur GitHub
```text
BurraTV/
├── latest.zip                        # Archive code source (décompressée par l'Action)
├── debug.keystore                    # Clé de signature persistante séparée
├── README.md                         # Cette documentation
└── .github/
    └── workflows/
        └── build-apk.yml             # Workflow unique (Cron 6h + Build APK + Release)
```

### Contenu interne de `latest.zip`
```text
latest.zip
├── core/
│   ├── priority_channels.json        # Chaînes épinglées (#1 Extremadura, #2 TVG, #3 Andalucía...)
│   └── build_catalog.py              # Agrégateur TDTChannels + Free-TV + IPTV-org + YouTube Live
├── docs/                             # Web App PWA + M3U + Catalogue JSON (pour GitHub Pages)
│   ├── index.html
│   ├── manifest.json
│   ├── sw.js
│   ├── icon.svg
│   ├── burratv.m3u
│   └── data/burratv_catalog.json
└── android/                          # Application Kotlin + Jetpack Compose + Media3 + YT + Cast
    ├── settings.gradle.kts
    ├── build.gradle.kts
    ├── gradle.properties
    └── app/
        ├── build.gradle.kts          # minSdk 24, universel armv7/arm64, Media3, YT 13.0, Cast
        └── src/main/
            ├── AndroidManifest.xml
            ├── assets/burratv_fallback.json
            ├── res/                  # Icônes + bannière Sony TV 320x180
            └── java/com/burratv/app/
                ├── MainActivity.kt
                ├── cast/{CastOptionsProvider.kt, CastManager.kt}
                ├── data/CatalogRepository.kt
                ├── model/ChannelModels.kt
                ├── player/TripleEnginePlayer.kt
                └── ui/{BurraViewModel.kt, BurraApp.kt, theme/Theme.kt}
```

---

## 10. Fonctionnement du `debug.keystore` séparé

Le fichier **`debug.keystore`** fourni séparément utilise les identifiants standard Android Debug :
* **Format :** PKCS12
* **Alias :** `androiddebugkey`
* **Mot de passe (`storepass` & `keypass`) :** `android`
* **Validité :** 10 000 jours (~27 ans)

À chaque compilation, `build-apk.yml` récupère automatiquement le `debug.keystore` posé à la racine de ton dépôt (tu peux même utiliser ton propre `debug.keystore` Android standard si tu en as déjà un !). Grâce à cette signature fixe, tu peux mettre à jour **BurraTV** sur ta Sony TV et ton smartphone en installant simplement le nouvel APK par-dessus l'ancien, **sans jamais désinstaller** ni perdre tes favoris.

---

## 11. Personnalisation (ajouter/épingler des chaînes)

Une fois que le premier run a extrait `core/` dans ton dépôt :
1. Édite directement **`core/priority_channels.json`** sur GitHub.
2. Ajoute ou réordonne tes chaînes (nom, flux HLS de secours, `@handle` YouTube, lecteur web officiel).
3. Enregistre : GitHub Actions met automatiquement à jour le catalogue JSON et `burratv.m3u` dans la minute suivante, et ton appli BurraTV les récupère automatiquement au prochain démarrage (sans même avoir besoin de recompiler l'APK !).

---

## 12. Dépannage & FAQ

* **Une chaîne affiche un écran noir en HLS ?**
  * Attends 3 secondes : BurraTV bascule automatiquement sur le miroir suivant, puis sur **YouTube Live**, puis sur le **Web Officiel**. Tu peux aussi appuyer sur **▶ (Flèche Droite)** sur la télécommande Sony pour forcer le changement de source instantanément.
* **L'erreur `Permission denied (403)` apparaît dans GitHub Actions ?**
  * Va dans **Settings → Actions → General → Workflow permissions**, sélectionne **Read and write permissions** et clique sur **Save**, puis relance l'action.
* **GitHub Pages ne propose pas le dossier `/docs` tout de suite ?**
  * C'est normal avant le premier run : lance d'abord l'Action **`BurraTV — Build APK & Auto-Update Chaînes`**, puis retourne dans **Settings → Pages** pour sélectionner la branche `main` et le dossier `/docs`.
* **Comment regarder Antena 3, Telecinco ou La 1 en France ?**
  * Ces chaînes nationales bloquent les IP françaises côté serveur. Active un VPN sur un serveur **Espagne** (sur la Sony TV ou le smartphone), puis désactive le filtre **`🇫🇷 Direct FR`** dans BurraTV.
