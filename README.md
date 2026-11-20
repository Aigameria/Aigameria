# 🎮 AIGAMERIA — Spatial Gaming Operating System

[![Production Build & Test](https://github.com/Aigameria/Aigameria/actions/workflows/deploy.yml/badge.svg)](https://github.com/Aigameria/Aigameria/actions/workflows/deploy.yml)
[![Live Production](https://img.shields.io/badge/Production-Aigameria.com-00F0FF?style=flat&logo=firefox)](https://aigameria.com)
[![Google ADK](https://img.shields.io/badge/Google_ADK-2.5.0-4285F4?style=flat&logo=google)](https://adk.dev/)
[![Firebase](https://img.shields.io/badge/Firebase-v10.13-FFCA28?style=flat&logo=firebase)](https://firebase.google.com/)
[![i18n](https://img.shields.io/badge/i18n-13_Languages-10B981?style=flat)](https://github.com/Aigameria/Aigameria)

**AIGAMERIA** is an AAA cross-game spatial operating system uniting 4 morphing game realms, a 3D holographic legend coach, omnichannel cinema analyzer, 3D tournament war room, reality court, and decentralized prediction arena.

Powered by **Google Agent Development Kit (`@google/adk`)**, AIGAMERIA runs **100% locally with zero external API dependencies**, while offering high-speed cloud acceleration via Google Gemini and Google Search Grounding when configured.

---

## 🌟 Key Pillars & Architecture

### 1. 🤖 Local AI Agents (Google ADK — Zero External Cost)
- **Root Coordinator Squad (`@google/adk`)**: Parallel execution of 4 specialized tools:
  - `adkVisionTelestratorTool`: Vector telestration & coordinate placement.
  - `adkLiveMetaPatchTool`: Live public Reddit & Wikimedia meta scraper.
  - `adkMicroMechanicsTool`: Sub-tick input extractor & frame-timing windows.
  - `adkCounterPlayTool`: Fatal mistake auditor & counter-play response generator.
- **Forensic Vision & Scoreboard Agent**: Native EXIF, PNG IHDR/tEXt chunk parser, and SHA-256 cryptographic proof generator for anti-cheat verification.
- **Tactical Drills Engine**: Full `chess.js` legal state validator and 3D pitch scenario simulator.
- **Hologram Live Persona Agent**: 3D Unreal Engine 5.8 MetaHuman digital twin with emotion and gesture lip-sync, responsive in both English and Persian.
- **Deterministic Offline Fallbacks**: Every agent responds instantly in sub-50ms when operating offline or without API keys.

### 2. 🌍 Global Internationalization (i18n)
- **Strict Default Language**: **English (`en`)** across the entire UI, 3D HUDs, modals, and error messages.
- **Universal Language Switcher**: Fast, accessible header dropdown with flags and native names.
- **13 World Languages Supported**:
  - 🇺🇸 **English (`en`)** — Default
  - 🇮🇷 **Persian / Farsi (`fa`)** — Full RTL Layout
  - 🇸🇦 **Arabic (`ar`)** — Full RTL Layout
  - 🇪🇸 **Spanish (`es`)**
  - 🇫🇷 **French (`fr`)**
  - 🇩🇪 **German (`de`)**
  - 🇨🇳 **Chinese (`zh`)**
  - 🇯🇵 **Japanese (`ja`)**
  - 🇰🇷 **Korean (`ko`)**
  - 🇷🇺 **Russian (`ru`)**
  - 🇧🇷 **Portuguese (`pt`)**
  - 🇹🇷 **Turkish (`tr`)**
  - 🇮🇳 **Hindi (`hi`)**
- **Dynamic Direction Handling**: Seamless toggle between LTR and RTL orientations with zero layout breakage.

### 3. 🔥 Production-Grade Firebase Integration
- **Authentication**: Email/Password registration, Google Sign-In, and instant Anonymous/Guest Mode with session persistence.
- **Firestore Collections**: Normalized schemas for `users`, `profiles`, `game_identities`, `match_histories`, `leaderboards`, `ai_agent_logs`, and `user_settings`.
- **Security Rules**: Production-hardened `firestore.rules` and `storage.rules` enforcing strict ownership, anti-cheat limits, and MIME-type restrictions.
- **Local Emulator Suite Support**: Out-of-the-box local testing without consuming cloud quotas.

### 4. 📱 Cross-Device & Responsive Matrix
Verified and tested across mobile, tablet, and desktop displays:
- **Mobile**: iPhone X/12/13 Mini (`375x812`), iPhone 11/XR (`414x896`), iPhone 14/15 (`390x844`)
- **Tablet**: iPad Mini/Air (`768x1024`), iPad Pro (`1024x1366`)
- **Desktop**: MacBook Air (`1280x800`), 15" Laptop (`1440x900`), Full HD (`1920x1080`), Ultrawide 2K (`2560x1440`)
- **PWA Ready**: Valid `manifest.json`, Service Worker offline shell, and standalone installability.

---

## 🚀 Quick Start

### Prerequisites
- **Node.js**: v20+ (v24 LTS recommended)
- **npm** or **bun**

### Installation
```bash
git clone https://github.com/Aigameria/Aigameria.git
cd Aigameria
npm install --legacy-peer-deps
```

### Environment Setup
Copy the example environment file:
```bash
cp .env.example .env
```
*(The application works 100% out of the box in offline/zero-cost mode without configuring any keys!)*

### Running the Development Server
```bash
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) in your browser.

### Running the Full Test Suite
```bash
# Run all unit, forensic, ADK, and E2E multi-device tests
npx tsx src/agents/internalAgents.test.ts
npx tsx src/agents/adkCoachSystem.test.ts
npx tsx src/services/offlineAgents.test.ts
npx tsx src/tests/e2eMultiDeviceVerification.test.ts
```

### Production Build
```bash
npm run build
```

---

## 🌐 Custom Domain & DNS Setup (`Aigameria.com`)

To bind your custom production domain to Firebase Hosting:

| Type | Host / Name | Value / Target | Notes |
| :--- | :--- | :--- | :--- |
| **A** | `@` (apex) | `199.36.158.100` | Firebase Primary IP |
| **A** | `@` (apex) | `199.36.158.100` | Firebase Secondary IP |
| **CNAME**| `www` | `aigameria-prod.web.app` | Subdomain Alias |
| **TXT** | `@` | `hosted-domain-verify=aigameria-prod` | Domain Ownership |

*SSL/HTTPS certificates are provisioned automatically by Let's Encrypt through Firebase once DNS propagates.*

---

## 📄 License
MIT License © 2026 AIGAMERIA Ecosystem.
