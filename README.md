# 🫏📺 BurraTV v11.1 — Suite TV Ultime (Auto-Update GitHub · Mode Simple Maman · Télécommande Android TV 100 % · Touches Couleurs · YouTube Sans Pub · Tesla 15")

**BurraTV v11.1** est une suite TV sombre & rouge ultra-épurée pour **Android TV (Sony Bravia KD-70XF8305, Hisense, Google TV)**, **Smartphone Android (Chromecast & PiP)**, **Web PWA**, **Playlist M3U8** et **Écran 15" Tesla**.

---

## 🔗 Liens permanents (`SupperFredo/BurraTV`)

| Usage | Lien permanent direct |
| :--- | :--- |
| **📥 APK Universel (Android TV + Smartphone)** | `https://github.com/SupperFredo/BurraTV/releases/latest/download/BurraTV-latest.apk` |
| **🚗 Mode Tesla 15" (Multi-Vue + Replays + YT)** | `https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🚗 Tesla Plein Écran (Theater)** | `https://www.youtube.com/redirect?q=https://SupperFredo.github.io/BurraTV/tesla.html` |
| **🌐 BurraTV Web / PWA** | `https://SupperFredo.github.io/BurraTV/` |
| **📋 Playlist M3U8 (TiviMate, Kodi, VLC)** | `https://SupperFredo.github.io/BurraTV/burratv.m3u` |
| **☁️ Sync Cloud (chaînes perso, ordre & favoris)** | `https://raw.githubusercontent.com/SupperFredo/BurraTV/main/docs/data/user_sync.json` |

---

## 📑 Table des matières

1. [Nouveautés majeures de la v11.1](#1-nouveautés-majeures-de-la-v111)
2. [Raccourcis complets & Touches Couleurs de la télécommande TV (🔴 🟢 🟡 🔵)](#2-raccourcis-complets--touches-couleurs-de-la-télécommande-tv----)
3. [Mode Simple (Maman) & Favoris persistants tout en haut](#3-mode-simple-maman--favoris-persistants-tout-en-haut)
4. [Auto-Update GitHub direct dans Android & Android TV](#4-auto-update-github-direct-dans-android--android-tv)
5. [Catalogue trié strictement (ES · PT · FR · ⚽ Sport) & Nouvelles chaînes](#5-catalogue-trié-strictement-es--pt--fr---sport--nouvelles-chaînes)
6. [YouTube TV / Mobile Sans Pub & SponsorBlock](#6-youtube-tv--mobile-sans-pub--sponsorblock)
7. [Traduction Audio & Vocale IA (Gemini 3.8) + 24 Comptes Diffuseurs](#7-traduction-audio--vocale-ia-gemini-38--24-comptes-diffuseurs)
8. [Auto-VPN 4-en-1 (FastestVPN, WireGuard, VPN Gate & Proxy vérifié HTTPS)](#8-auto-vpn-4-en-1-fastestvpn-wireguard-vpn-gate--proxy-vérifié-https)
9. [Déploiement sur GitHub & Installation](#9-déploiement-sur-github--installation)

---

## 1. Nouveautés majeures de la v11.1

* **🎮 Navigation télécommande Android TV débloquée dans le lecteur :** quand la barre OSD s'affiche, les flèches **▲ ▼ ◀ ▶** et **OK** parcourent désormais **tous** les boutons du haut (`←`, `🎙️`, `✏️`, `❤️`, `🛡️ VPN`) et du bas (`🤖 Trad ⚙`, `🤖 IA`, `2 Flux`, `CC`, `Format`, `⏱️`, `🎬 Replay`, `📌`, `HLS #1/#2`, `Web`).
* **📍 Retour exact à ta position :** quitter une chaîne conserve exactement la position de défilement de ta grille (`Direct`, `Mode Simple`, `Guide`, `Replay`) et remet automatiquement le focus TV sur la chaîne que tu viens de quitter.
* **🎨 Touches de couleur 🔴 🟢 🟡 🔵 actives partout** sur les télécommandes Sony, Hisense, Philips et Android TV.
* **🎙️ Micro en haut à droite réparé sur Android TV :** ajout des `<queries>` de reconnaissance vocale + `RECORD_AUDIO` + bascule automatique vers la **Recherche TV intégrée** si la TV n'expose pas d'intent vocal système.
* **🫏 Logo & en-tête ultra-épurés :** icône écran d'accueil, bannière TV et en-tête affichent uniquement l'âne moderne (aucun texte parasite dessous) et la ligne doublon Extremadura/Galicia/Andalucía en haut a été supprimée.
* **⚡ Démarrage instantané & stabilité TV :** chargement local en moins de 150 ms, tâches EPG / Replays / Update échelonnées, listes mémoïsées et cache images Coil plafonné à 15 % RAM.

---

## 2. Raccourcis complets & Touches Couleurs de la télécommande TV (🔴 🟢 🟡 🔵)

| Touche télécommande TV | Accueil / Grille | Lecteur Direct (OSD masqué) | Lecteur Direct (OSD affiché) |
| :--- | :--- | :--- | :--- |
| **🔴 ROUGE** | **⭐ Basculer sur Favoris / Tout** | **❤️ Ajouter / Retirer Favori** | **❤️ Ajouter / Retirer Favori** |
| **🟢 VERTE** | **🛡️ Sélecteur VPN rapide** | **🤖 Ouvrir Traduction IA** | **🤖 Ouvrir Traduction IA** |
| **🟡 JAUNE** | **👵 Mode Simple (Maman) ↔ Complet** | **🔄 Changer de source** (`HLS/YT/Web`) | **🔄 Changer de source** |
| **🔵 BLEUE** | **▶️ Ouvrir YouTube TV Sans Pub** | **🤖 Ouvrir Assistant IA Gemini** | **🤖 Ouvrir Assistant IA Gemini** |
| **▲ / ▼** | Naviguer dans la grille | Chaîne suiv. / préc. | Naviguer haut / bas entre barres |
| **◀ / ▶** | Naviguer dans la grille | Afficher OSD + focus boutons | Naviguer sur **tous** les boutons |
| **CH+ / CH-** | — | Chaîne suiv. / préc. | Chaîne suiv. / préc. |
| **OK / Centre** | Ouvrir chaîne | Afficher OSD + focus boutons | Valider le bouton sélectionné |
| **MENU** | — | Afficher OSD | Masquer / Afficher OSD |
| **Chiffres `0`–`9`** | Zapping direct par numéro | Zapping direct par numéro | Zapping direct par numéro |
| **BACK (Retour)** | Retour / Fermer | Quitter vers la même chaîne | Quitter vers la même chaîne |

---

## 3. Mode Simple (Maman) & Favoris persistants tout en haut

* **Activer le Mode Simple (Maman) :** touche **🟡 JAUNE** sur l'accueil, ou **`⚙️ Réglages → 👵 Mode Simple (Maman)`**. Affiche de grandes cartes lisibles avec de gros logos, les favoris en tête, 6 filtres simples et un lecteur épuré (`⏮ Préc.`, `⏭ Suiv.`, `❤️ Favori`, `🔄 Source`, `✖ Retour`).
* **Favoris persistants :** sauvegardés de façon synchrone (`commit()`) + fusion intelligente local ↔ GitHub (les favoris ajoutés localement ne sont plus jamais écrasés au redémarrage) et **toujours affichés en haut de la liste**.

---

## 4. Auto-Update GitHub direct dans Android & Android TV

* **Vérification automatique** à chaque lancement (6,5 s après ouverture, sans ralentir la TV) sur les Releases de **`SupperFredo/BurraTV`**.
* Si une nouvelle version existe, un badge rouge **`⬇️ vX.Y`** apparaît à côté du logo âne (et un bouton dédié dans **`⚙️ Réglages`**) : téléchargement direct dans l'appli avec barre de progression et lancement automatique de l'installateur Android (pense juste à autoriser une fois *Installer des applications inconnues* pour BurraTV).

---

## 5. Catalogue trié strictement (ES · PT · FR · ⚽ Sport) & Nouvelles chaînes

* **Tri strict par pays :** fini les chaînes espagnoles qui apparaissaient dans `🇵🇹 PT` (filtre strict sur `M3UPT.m3u`, suppression des radios et flux hors-sujet).
* **Fusion `Foot` + `NHL` → onglet unique `⚽ Sport` :** regroupe tout le sport avec ajout de **beIN SPORTS France**, **Sport TV Portugal**, **Canal+ Sport & Foot**, **RMC Sport**, **Eurosport France**, **Teledeporte (RTVE)**, **Red Bull TV (FR / International HD)** (fini l'espagnol LATAM), **Aragón TV** en HLS natif (sans page web) et **Beira Baixa TV** dans `🇵🇹 Portugal`.

---

## 6. YouTube TV / Mobile Sans Pub & SponsorBlock

* 4ᵉ onglet principal (ou touche **🔵 BLEUE** sur l'accueil TV) : mode **`✨ Auto`** (Mobile sombre tactile + PiP sur smartphone, YouTube TV 1080p/4K VP9 sur Android TV), bloqueur de pubs multi-couches + **SponsorBlock** + connexion compte Google isolée (sans toucher aux cookies TF1+/M6+).

---

## 7. Traduction Audio & Vocale IA (Gemini 3.8) + 24 Comptes Diffuseurs

* **Traduction Vocale IA (touche 🟢 VERTE dans le lecteur) :** capture audio numérique sans micro dans ExoPlayer → **Gemini 3.8 Flash** (auto-guérison anti-404) → sous-titres + doublage vocal TTS.
* **24 Comptes locaux (`🔐 Comptes`) :** TF1+, M6+, france.tv, Canal+, beIN SPORTS FR, Sport TV PT, DAZN, RMC Sport, Eurosport, RTS, RTBF, RTL Play, RTVE, Atresplayer, Mitele, RTP, OPTO/SIC, TVI Player…

---

## 8. Auto-VPN 4-en-1 (FastestVPN, WireGuard, VPN Gate & Proxy vérifié HTTPS)

* Sélecteur **`🛡️ VPN`** en haut de chaque chaîne (ou touche **🟢 VERTE** sur l'accueil) : WireGuard natif, OpenVPN FastestVPN / VPN Gate, Proxy SOCKS5 FastestVPN et Proxys gratuits désormais vérifiés en **HTTPS réel** avant activation.

---

## 9. Déploiement sur GitHub & Installation

1. Sur **`https://github.com/SupperFredo/BurraTV`** (dépôt **Public**) : remplace **`latest.zip`**, **`README.md`** et **`.github/workflows/build-apk.yml`** (conserve **`debug_keystore.zip`**).
2. Laisse les 2 jobs GitHub Actions passer au vert (~3-4 min) : les versions suivantes pourront ensuite se mettre à jour **en 1 clic depuis l'app BurraTV**.
