# 🫏📺 BurraTV v12.3 — Suite TV Ultime (Interprète Gemini Live Simultané · Voix Humaine Gemini Studio TTS · Résolveur Live · Style BurraMusic · Tesla 15")

**BurraTV v12.3** embarque une **triple architecture de doublage vocal humain en temps réel** (Interprète simultané Gemini Live WebSocket, Voix Humaine Gemini Studio TTS et mode fluide sans compte) sur **Android TV (Sony Bravia, Hisense, Mi Box, Google TV)**, **Smartphone Android (Chromecast & PiP)**, **Web PWA**, **Playlist M3U8** et **Écran 15" Tesla**.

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

1. [Nouveautés v12.3 — Triple Moteur de Voix Humaine & Interprète Simultané](#1-nouveautés-v123--triple-moteur-de-voix-humaine--interprète-simultané)
2. [Raccourcis complets & Touches Couleurs télécommande TV](#2-raccourcis-complets--touches-couleurs-télécommande-tv)
3. [Résolveur Direct Temps Réel, Micro TV Natif & Anti-Cache](#3-résolveur-direct-temps-réel-micro-tv-natif--anti-cache)
4. [Déploiement sur GitHub & Mise à jour](#4-déploiement-sur-github--mise-à-jour)

---

## 1. Nouveautés v12.3 — Triple Moteur de Voix Humaine & Interprète Simultané

* **🔴 Niveau 3 — Interprète Simultané Gemini Live (`GeminiLiveInterpreter.kt`) :**
  * Nouveau mode **`🔴 Live Simultané`** dans **Trad IA** : diffuse l'audio ExoPlayer en continu (trames 16 kHz / 250 ms) vers le WebSocket Gemini Live (découverte automatique du meilleur modèle `bidiGenerateContent` disponible sur ta clé) et joue directement la voix humaine 24 kHz en streaming continu avec sous-titres synchronisés.
  * Bascule automatique et silencieuse sur **Audio IA + Gemini Studio TTS** si le quota Live atteint sa limite.
* **🎙️ Niveau 2 — Voix Humaine Gemini Studio TTS (`LiveVoiceDubber.kt`) :**
  * Nouveau profil **`🎙️ Gemini Studio`** (et utilisé automatiquement en **`✨ Auto Naturelle`** dès que ta clé API Gemini est renseignée) avec **5 voix humaines au choix** (`Kore`, `Puck`, `Aoede`, `Fenrir`, `Charon`) rendues en PCM 24 kHz natif.
* **🌊 Niveau 1 — Fluidité sans coupure & Mémoire de contexte (également actif sans compte) :**
  * **File d'enchaînement souple à 1 phrase :** laisse finir la phrase en cours au lieu de couper en plein mot.
  * **Mémoire de contexte glissante (2 phrases) :** liaisons naturelles et pronoms cohérents entre blocs de 2–3 s, vitesse naturelle **`1.05x`** et secours automatique Cloud Gratuit / Android Neural HD.

---

## 2. Raccourcis complets & Touches Couleurs télécommande TV

| Touche télécommande TV | Accueil / Grille | Lecteur Direct (OSD masqué) | Lecteur Direct (OSD affiché) |
| :--- | :--- | :--- | :--- |
| **ROUGE** | Favoris / Tout | Ajouter / Retirer Favori | Ajouter / Retirer Favori |
| **VERTE** | Sélecteur VPN rapide | Ouvrir Trad IA | Ouvrir Trad IA |
| **JAUNE** | Mode Simple (Maman) ↔ Complet | Changer de source | Changer de source |
| **BLEUE** | Ouvrir YouTube TV Sans Pub | Ouvrir Assistant IA | Ouvrir Assistant IA |
| **▲ / ▼** | Naviguer grille | Chaîne suiv. / préc. | Naviguer haut / bas |
| **◀ / ▶** | Naviguer grille | Afficher OSD + focus | Naviguer sur **tous** les boutons |
| **CH+ / CH-** | — | Chaîne suiv. / préc. | Chaîne suiv. / préc. |
| **OK / Centre** | Ouvrir chaîne | Afficher OSD + focus | Valider le bouton sélectionné |
| **MENU** | — | Afficher OSD | Masquer / Afficher OSD |
| **BACK (Retour)** | Retour / Fermer | Quitter vers la même chaîne | Quitter vers la même chaîne |

---

## 3. Résolveur Direct Temps Réel, Micro TV Natif & Anti-Cache

* **Résolveur côté appareil (`LiveStreamResolver.kt`) :** flux `.m3u8` frais avec ton IP française pour **RTP 1/2/3/INT/Açores/Madeira**, **Aragón TV**, **Telemadrid INT** et **Andalucía TV** (zéro Canal Sur 2 + logo vert `atv` embarqué + garde-fou 9 s).
* **Micro Android TV natif (`VoiceSearchOverlay.kt`)**, **Mode Simple (Maman)**, **Anti-Cache `?t=`**, **Auto-Update GitHub 1-clic** et mise à jour des flux **toutes les 6 heures**.

---

## 4. Déploiement sur GitHub & Mise à jour

Remplace **`latest.zip`**, **`README.md`** et **`.github/workflows/build-apk.yml`** sur **`https://github.com/SupperFredo/BurraTV`** (conserve **`debug_keystore.zip`**), puis mets à jour en 1 clic via **Réglages → Vérifier mise à jour GitHub**.
