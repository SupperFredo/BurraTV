# 🫏📺 BurraTV v3.0 — TV Direct, Auto-VPN FastestVPN, Foot Européen, NHL, Guide EPG, Replays & Mode Tesla 15"

**BurraTV** est une suite complète, épurée, gratuite et auto-actualisée pour regarder en direct et en replay toutes les chaînes **espagnoles**, **portugaises**, **françaises**, **tout le football européen** (Ligue des Champions, Europa League, Conference League, Liga Portugal, Premier League / FA Cup, LaLiga, Serie A, Bundesliga) et la **NHL** — avec **Auto-VPN FastestVPN intégré** (qui s'active et se coupe tout seul selon la chaîne), optimisée pour la télécommande de ta **Sony Bravia Android TV KD-70XF8305 (70")**, ton **smartphone Android avec Chromecast**, et l'**écran 15" de ta Tesla**.

---

## 🔗 Liens permanents (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **📥 APK Universel (Sony TV + Mobile)** | `https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk` |
| **🚗 Mode Tesla 15" (Écran tactile)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (Supercharge / Parking)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA (PC, Mobile, Tablette)** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, Televizo, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **📄 Catalogue JSON temps réel (GitHub Raw)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/burratv_catalog.json` |

---

## 📑 Table des matières

1. [Nouveautés majeures de la v3.0](#1-nouveautés-majeures-de-la-v30)
2. [Auto-VPN FastestVPN intégré (Auto-ON par chaîne / Auto-OFF au retour)](#2-auto-vpn-fastestvpn-intégré-auto-on-par-chaîne--auto-off-au-retour)
3. [Catalogue complet : Espagne, Portugal, France, Foot Européen & NHL](#3-catalogue-complet--espagne-portugal-france-foot-européen--nhl)
4. [Guide TV (EPG auto-update) & 28 portails Replays intégrés](#4-guide-tv-epg-auto-update--28-portails-replays-intégrés)
5. [Regarder BurraTV dans ta Tesla (Écran 15" & Plein Écran Theater)](#5-regarder-burratv-dans-ta-tesla-écran-15--plein-écran-theater)
6. [Déploiement & Direct Release sur GitHub (`SupperFredo/BurraTV`)](#6-déploiement--direct-release-sur-github-supperfredoburratv)
7. [Installer BurraTV v3.0 sur ta Sony Bravia KD-70XF8305](#7-installer-burratv-v30-sur-ta-sony-bravia-kd-70xf8305)
8. [Raccourcis de la télécommande Sony](#8-raccourcis-de-la-télécommande-sony)
9. [Smartphone Android & Chromecast vers la Sony TV](#9-smartphone-android--chromecast-vers-la-sony-tv)
10. [Utiliser la 2ᵉ solution : Web PWA & Playlist M3U8 (TiviMate / Kodi)](#10-utiliser-la-2e-solution--web-pwa--playlist-m3u8-tivimate--kodi)
11. [Architecture & Contenu de `latest.zip`](#11-architecture--contenu-de-latestzip)
12. [Personnalisation (ajouter chaînes, pays VPN ou replays)](#12-personnalisation-ajouter-chaînes-pays-vpn-ou-replays)
13. [Dépannage & FAQ](#13-dépannage--faq)

---

## 1. Nouveautés majeures de la v3.0

* **🛡️ Auto-VPN FastestVPN natif (`WireGuard GoBackend` + Proxy SOCKS5)** : chaque chaîne géobloquée embarque son code pays (`ES`, `CH`, `BE`, `UK`, `PT`, `DE`, `IE`, `IT`). BurraTV monte automatiquement le bon tunnel FastestVPN à l'ouverture de la chaîne et **coupe le VPN tout seul** dès que tu reviens sur une chaîne France OK ou que tu quittes le lecteur.
* **⚽ Tout le Football Européen** : Ligue des Champions, Europa League, Conference League, Liga Portugal, Premier League / FA Cup, LaLiga / Copa del Rey, Serie A / Coppa Italia, Bundesliga & Ligue 1 / Coupe de France.
* **🏒 Univers NHL dédié** : match offert DAZN, NHL Officiel, TVA Sports & RDS en français, ProSieben Maxx / ran NHL.
* **🚗 Mode Tesla 15" dédié (`docs/tesla.html`)** : interface paysage pensée pour l'écran tactile Tesla avec bascule plein écran et raccourci **Tesla Theater Fullscreen**.
* **📅 Guide TV EPG auto-actualisé** toutes les 2 heures en arrière-plan (ES + PT + FR) + **🎬 28 portails Replays**.
* **✨ Interface épurée** : logo Âne BurraTV noir & rouge, 3 onglets simples (`📺 Direct` · `📅 Guide TV` · `🎬 Replay`), logos nets sur pastille claire avec monogramme de secours, zéro chevauchement avec les barres système.

---

## 2. Auto-VPN FastestVPN intégré (Auto-ON par chaîne / Auto-OFF au retour)

BurraTV v3.0 intègre le vrai moteur **WireGuard Android (`com.wireguard.android:tunnel`)** ainsi qu'un **Proxy SOCKS5 par flux** et un lanceur rapide pour l'application **FastestVPN**.

### Comment configurer ton compte FastestVPN en 2 minutes (1 seule fois)
1. Connecte-toi à ton espace membre **FastestVPN** (portail web → *Manual Configuration / WireGuard Config Generator*).
2. Télécharge les fichiers `.conf` WireGuard des pays qui t'intéressent le plus :
   * **`CH` (Suisse)** → **RTS 2** (Ligue des Champions & Europa League en **français** !)
   * **`BE` (Belgique)** → **RTL Club** & **RTBF Tipik** (Ligue des Champions & Europa League en **français** !)
   * **`UK` (Royaume-Uni)** → **BBC One** & **ITV1** (FA Cup, Carabao Cup, Match of the Day)
   * **`ES` (Espagne)** → **La 1 RTVE**, **Teledeporte**, **Gol Play**, **Antena 3**, **Telecinco**
   * **`PT` (Portugal)** → **SIC**, **TVI**, **RTP 1** (Europa League & Liga Portugal si géobloqués lors des matchs)
   * **`DE` / `IE` / `IT`** → **ZDF / RTL / ran NHL**, **RTÉ 2**, **TV8 Italia / RAI Sport**
3. Dans **BurraTV**, appuie sur le bouton **`🛡️ VPN`** (en haut à droite) :
   * Laisse **`Auto-VPN par chaîne`** activé.
   * Sélectionne le pays (ex. `CH`), colle le contenu du `.conf` FastestVPN, clique sur **Enregistrer**.
4. **C'est terminé !** Désactive la pastille `🇫🇷 FR OK` (mode **`🌍 + Auto-VPN`**) et clique sur **RTS 2 Suisse** :
   * BurraTV active **tout seul** le tunnel FastestVPN Suisse (la 1ʳᵉ fois, Android te demande simplement de valider l'autorisation VPN).
   * Dès que tu zappes sur **Extremadura TV**, **TV Galicia**, **Andalucía TV**, **RTP** ou **France 2** (ou que tu appuies sur **Retour**), **BurraTV coupe le VPN automatiquement** pour te redonner 100 % de ta connexion française !

> **Alternative Proxy SOCKS5 FastestVPN :** Dans la même fenêtre `🛡️ VPN`, tu peux aussi renseigner un serveur **Proxy SOCKS5 FastestVPN** + tes identifiants FastestVPN. Il ne s'applique qu'aux flux vidéo géobloqués dans ExoPlayer sans toucher au réseau global de la TV ou du téléphone.

---

## 3. Catalogue complet : Espagne, Portugal, France, Foot Européen & NHL

### 🇪🇸 Espagne (Prioritaires #1, #2, #3 + +400 chaînes TDT)
* **#1 Extremadura TV (SAT)** — HLS vérifiés + YouTube `@CanalExtremadura` + Replay A la Carta (`FR OK`).
* **#2 TV Galicia (TVG Europa)** — HLS vérifiés + YouTube Live 24/7 `@TVG` (Radio filtrée) + Replay AGalega (`FR OK`).
* **#3 Andalucía TV (Canal Sur)** — HLS vérifiés + YouTube Live `@canalsur` + Replay Canal Sur Más (`FR OK`).
* **Canal 24h RTVE, Telemadrid INT, Aragón TV INT, TV3 CAT, ETB Basque** (`FR OK`) + **La 1, La 2, Antena 3, Telecinco, Cuatro, La Sexta, Gol Play** (`🛡️ Auto-VPN ES`).

### 🇵🇹 Portugal (`LITUATUI/M3UPT` + Free-TV + YouTube + Replays)
* **RTP Internacional, RTP 1 (Taça & Seleção), RTP 2, RTP 3, RTP Açores, RTP Madeira** + **RTP Play**.
* **SIC (Europa League PT), SIC Notícias** + **OPTO**.
* **TVI (LDC & Foot PT), CNN Portugal** + **TVI Player**.
* **Porto Canal (FC Porto), Canal 11 (FPF)** + **Liga Portugal HD**.

### 🇫🇷 France (TNT, Infos & Replays)
* **France 2 (Coupe de France), France 3, ARTE, BFM TV, CNEWS, France 24 FR, TF1 (Bleus / TF1+), M6 & W9 (Finale LDC / M6+)** + **france.tv**, **ARTE.tv**.

### ⚽ Tout le Football Européen
| Compétition | Chaînes intégrées dans BurraTV | Langue | Accès |
| :--- | :--- | :--- | :--- |
| **🏆 Ligue des Champions (UCL)** | **M6** (Finale), **RTS 2**, **RTL Club**, **RTÉ 2**, **TVI**, **ZDF**, **UEFA.tv**, **Canal+ Sport YT** | **Français**, PT, EN, DE | `FR OK` + `🛡️ Auto-VPN CH/BE/IE/DE` |
| **🟠 Europa & Conference League** | **SIC** (PT), **W9/M6+**, **RTS 2** (CH), **RTBF Tipik** (BE), **TV8 Italia**, **RTL DE**, **UEFA.tv** | **Français**, PT, IT, DE | `FR OK` + `🛡️ Auto-VPN PT/CH/BE/IT` |
| **🇵🇹 Championnat Portugais** | **RTP 1**, **SIC**, **TVI**, **Porto Canal**, **Canal 11**, **Liga Portugal HD** | Portugais | `FR OK` + `🛡️ Auto-VPN PT` |
| **🏴󠁧󠁢󠁥󠁮󠁧󠁿 Foot Anglais (PL & FA Cup)** | **BBC One / iPlayer**, **ITV1 / ITVX**, **Premier League & Sky Sports** | Anglais | `FR OK` (résumés) + `🛡️ Auto-VPN UK` |
| **🇪🇸 Foot Espagnol (LaLiga & Copa)** | **Real Madrid TV**, **La 1 RTVE**, **Teledeporte**, **Gol Play**, **LaLiga HD** | Espagnol | `FR OK` + `🛡️ Auto-VPN ES` |
| **🇮🇹🇩🇪🇫🇷 Italie, Allemagne, France** | **TV8 / RAI Sport**, **ZDF / Sportstudio**, **La chaîne L'Équipe**, **France 2**, **FIFA+** | FR, IT, DE | `FR OK` + `🛡️ Auto-VPN IT/DE` |

### 🏒 NHL (Hockey Gratuit)
* **DAZN NHL.tv** (match gratuit offert par journée — `FR OK`), **TVA Sports** & **RDS** (**Français** — `FR OK`), **NHL Officiel (`@NHL`)** (`FR OK`), **ProSieben Maxx / ran NHL** (`🛡️ Auto-VPN DE`), **Sport en France** & **Red Bull TV**.

---

## 4. Guide TV (EPG auto-update) & 28 portails Replays intégrés

* **📅 Guide TV auto-update** : BurraTV charge et fusionne automatiquement les guides XMLTV **Espagne (`tdtchannels`) + Portugal (`M3UPT`) + France (`epg.lat`)** au démarrage et **les rafraîchit automatiquement toutes les 2 heures**. Chaque carte affiche l'émission en cours, la barre de progression rouge et l'émission suivante.
* **🎬 28 portails Replays officiels** : accessibles dans l'onglet **Replay** (ou en 1 clic depuis chaque chaîne et le lecteur plein écran) : *Canal Extremadura A la Carta, AGalega, Canal Sur Más, RTVE Play, 3Cat, Atresplayer, Mitele, RTP Play, OPTO, TVI Player, Liga Portugal, Porto Canal, france.tv, ARTE.tv, TF1+, M6+, L'Équipe, UEFA.tv, Premier League, BBC Sport, LaLiga, RTS Sport, RTBF Auvio, FIFA+, NHL.com, NHL YouTube, TVA Sports & Red Bull TV*.

---

## 5. Regarder BurraTV dans ta Tesla (Écran 15" & Plein Écran Theater)

BurraTV inclut une page spécialement conçue pour l'**écran paysage 15" de ta Tesla** (`docs/tesla.html`), avec grands boutons tactiles, fond noir OLED, bascule plein écran et accès instantané à **Extremadura TV, TV Galicia, Andalucía TV, Portugal, France, Foot Européen, NHL et Replays**.

### Méthode 1 — Directement dans le Navigateur Tesla (10 secondes)
1. Assure-toi que **GitHub Pages** est activé sur `SupperFredo/BurraTV` (*Settings → Pages → Branche `main` / dossier `/docs` → Save*).
2. Dans la Tesla (en mode **P / Parking** ou pendant une **Supercharge**), ouvre le **Navigateur Web**.
3. Entre l'adresse permanente et ajoute-la aux **Favoris Tesla** :
   ```text
   https://SupperFredo.github.io/BurraTV/tesla.html
   ```
   *(Même si tu ouvres `https://SupperFredo.github.io/BurraTV/`, le site détecte automatiquement le navigateur Tesla et te bascule en Mode Tesla 15" !)*

### Méthode 2 — 100 % Plein Écran (sans la barre d'adresse Tesla) en mode Theater
Pour profiter des **15 pouces en vrai plein écran** pendant une recharge au Superchargeur :
1. Sur l'écran Tesla, clique sur le bouton **`🚗 Theater Fullscreen`** dans la barre basse de BurraTV Tesla (ou ouvre l'application **YouTube** dans **Tesla Theater** puis visite ce lien) :
   ```text
   https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html
   ```
2. Confirme **"Aller sur le site"** : la Tesla lance **BurraTV** dans le conteneur Theater **sans aucune barre d'adresse**, puis appuie sur **`⛶ Plein écran`** en haut à gauche de la vidéo !

### Méthode 3 — Chaînes géobloquées (RTS 2, BBC, La 1...) dans la Tesla
Le navigateur de la Tesla n'exécute pas d'application VPN en natif. Si tu veux regarder une chaîne géobloquée (ex. un match de Ligue des Champions sur **RTS 2 Suisse** ou **RTL Club Belgique**) pendant une recharge :
1. Active le **Partage de connexion Wi-Fi** sur ton smartphone (connecté à **FastestVPN** sur le pays souhaité — avec partage VPN actif ou via ton routeur/téléphone).
2. Connecte la Tesla en **Wi-Fi** à ton téléphone, ouvre **BurraTV Mode Tesla**, passe le filtre en **`🌍 + VPN`** et lance le match !

---

## 6. Déploiement & Direct Release sur GitHub (`SupperFredo/BurraTV`)

1. Dans ton dépôt **Public** **`https://github.com/SupperFredo/BurraTV`** :
   * Remplace **`latest.zip`** et **`README.md`** à la racine.
   * Remplace **`.github/workflows/build-apk.yml`** (garde bien le point devant `.github`).
   * Garde **`debug_keystore.zip`** (déjà présent à la racine).
2. Vérifie que *Settings → Actions → General → Workflow permissions* est sur **Read and write permissions**.
3. Le workflow se lance automatiquement et crée ta **Direct Release** via `gh release create` (**0 Mo de quota Artifacts**).
4. Active *Settings → Pages → Branche `main` / `/docs` → Save* pour activer le **Mode Tesla 15"**, la **Web App PWA** et le lien **`burratv.m3u`**.

---

## 7. Installer BurraTV v3.0 sur ta Sony Bravia KD-70XF8305

L'APK universel (`armeabi-v7a` 32-bit + `arm64-v8a` 64-bit, `minSdk = 24`) s'installe directement par-dessus la version précédente sans rien désinstaller :
* **Via Downloader (sur la Sony TV)** :
  ```text
  https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk
  ```
* **Via Send Files to TV** : télécharge `BurraTV-latest.apk` sur ton téléphone depuis **Releases** puis envoie-le sur la Sony TV.

---

## 8. Raccourcis de la télécommande Sony

| Touche télécommande Sony | Accueil / Guide / Replay | Lecteur plein écran |
| :--- | :--- | :--- |
| **Flèches ▲ ▼ ◀ ▶** | Navigation fluide avec contour rouge vif (onglets, pays, cartes) | **▲ / ▼** : Zapper chaîne suivante / précédente |
| **CH+ / CH-** | — | Zapper chaîne suivante / précédente |
| **▶ (Droite)** ou **MENU** | Déplacement à droite | Changer de source (**HLS #1 → HLS #2 → YouTube Live → Web**) |
| **◀ (Gauche)** | Déplacement à gauche | Ajouter / retirer des favoris |
| **OK / Centre** | Lancer la chaîne / le Replay | Afficher / masquer le bandeau EPG, Auto-VPN & sources |
| **BACK (Retour)** | Revenir en arrière / Quitter | Revenir à la grille (**et désactiver l'Auto-VPN automatiquement !**) |

---

## 9. Smartphone Android & Chromecast vers la Sony TV

1. Installe le même **`BurraTV-latest.apk`** sur ton smartphone.
2. Connecte téléphone et **Sony Bravia KD-70XF8305** au même Wi-Fi.
3. Appuie sur l'**icône Chromecast** en haut à droite de BurraTV, sélectionne ta Sony TV et lance n'importe quelle chaîne HLS !

---

## 10. Utiliser la 2ᵉ solution : Web PWA & Playlist M3U8 (TiviMate / Kodi)

* **BurraTV Web / PWA** : `https://SupperFredo.github.io/BurraTV/`
* **Mode Tesla 15"** : `https://SupperFredo.github.io/BurraTV/tesla.html`
* **Playlist M3U8 universelle** (TiviMate, Kodi, Televizo, VLC) :
  ```text
  https://SupperFredo.github.io/BurraTV/burratv.m3u
  ```

---

## 11. Architecture & Contenu de `latest.zip`

```text
SupperFredo/BurraTV (Racine GitHub)
├── latest.zip                        # Code source v3.0 (android/, core/, docs/)
├── debug_keystore.zip                # Signature persistante (mises à jour sans perte)
├── README.md                         # Cette documentation
└── .github/workflows/build-apk.yml   # Direct Release (gh release create, 0 Artifact)

Contenu de latest.zip :
├── core/
│   ├── priority_channels.json        # ES, PT, FR, Foot EU, NHL + tags required_vpn
│   ├── replays.json                  # 28 portails Replays officiels
│   └── build_catalog.py              # Agrégateur + vérificateur réel #EXTM3U
├── docs/
│   ├── index.html                    # BurraTV Web App / PWA
│   ├── tesla.html                    # BurraTV Mode Tesla 15" (Theater Fullscreen)
│   ├── icon.svg                      # Logo Âne vectoriel
│   ├── burratv.m3u                   # Playlist M3U8 multi-pays
│   └── data/burratv_catalog.json     # Catalogue JSON auto-actualisé
└── android/
    └── app/src/main/java/com/burratv/app/
        ├── MainActivity.kt           # TV/Mobile + Permission VPN Android + Auto-Off
        ├── vpn/AutoVpnManager.kt     # WireGuard FastestVPN + Proxy SOCKS5 + App
        ├── cast/CastManager.kt       # Chromecast Google Cast
        ├── data/CatalogRepository.kt # GitHub Raw + Pages + EPG ES/PT/FR
        ├── player/TripleEnginePlayer.kt # Media3 ExoPlayer + YouTube 13.0 + WebView
        └── ui/{BurraViewModel.kt, BurraApp.kt, theme/Theme.kt}
```

---

## 12. Personnalisation (ajouter chaînes, pays VPN ou replays)

* **Ajouter une chaîne ou changer son pays `required_vpn`** : édite `core/priority_channels.json` sur GitHub.
* **Ajouter un portail Replay** : édite `core/replays.json` sur GitHub.
* L'Action GitHub rafraîchit le catalogue en 30 s et ton appli + Mode Tesla récupèrent tout automatiquement.

---

## 13. Dépannage & FAQ

* **Le VPN ne se lance pas la 1ʳᵉ fois sur une chaîne géobloquée ?**
  * Vérifie que tu as bien collé ton fichier `.conf` WireGuard FastestVPN pour le pays concerné (ex. `CH` ou `ES`) dans le menu **`🛡️ VPN`**, et accepte la fenêtre système Android *"Demande de connexion VPN"* la première fois.
* **L'Auto-VPN se coupe-t-il vraiment tout seul ?**
  * Oui : dès que tu zappes sur une chaîne `FR OK` (Extremadura TV, TV Galicia, Andalucía TV, France 2, RTP…), que tu reviens à l'accueil avec **Retour**, ou que tu fermes BurraTV, `AutoVpnManager` exécute automatiquement `Tunnel.State.DOWN`.
* **Sur Tesla, la vidéo YouTube Live ou HLS ne démarre pas en roulant ?**
  * Par sécurité constructeur, Tesla autorise la lecture vidéo uniquement en mode **P (Parking)** / **Superchargeur**.
* **Comment forcer la mise à jour du Guide TV ou des chaînes ?**
  * Appuie sur l'icône **Actualiser (`↻`)** en haut à droite : BurraTV recharge le catalogue depuis GitHub Raw et met à jour les 3 guides EPG (ES + PT + FR).
