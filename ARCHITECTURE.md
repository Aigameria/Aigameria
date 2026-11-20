# 🏛️ AIGAMERIA Architecture & Technical Specifications

This document outlines the end-to-end system topology, data flows, local ADK multi-agent pipeline, and security model of AIGAMERIA.

---

## 1. High-Level System Topology

```mermaid
graph TD
    Client["React 19 + Three.js Client (Vite PWA)"]
    
    subgraph Local_Edge["Local Edge Runtime (Express + Google ADK)"]
        Router["Express REST & WebSocket Server"]
        ADK["@google/adk Multi-Agent Coordinator"]
        Forensics["Forensic EXIF & Chunk Parser"]
        ChessEngine["chess.js Tactical Engine"]
        PersonaTwin["MetaHuman Hologram Engine"]
    end
    
    subgraph Cloud_Tier["Zero-Cost / Cloud Tier"]
        Gemini["Google Gemini 2.5 / Hydrogen (Optional Accel)"]
        FirebaseAuth["Firebase Auth (Email, Google, Guest)"]
        Firestore["Cloud Firestore (Indexed Collections)"]
        FirebaseStorage["Cloud Storage (Media & Evidence)"]
    end
    
    Client -->|Local API / State| Router
    Router --> ADK
    Router --> Forensics
    Router --> ChessEngine
    Router --> PersonaTwin
    
    ADK -.->|Optional Grounding| Gemini
    Client -->|Client SDK / Auth| FirebaseAuth
    Client -->|Telemetry / Quests| Firestore
    Client -->|Avatars & Evidence| FirebaseStorage
```

---

## 2. Local Google ADK Multi-Agent Pipeline

The core tactical analysis engine is implemented in `src/agents/adkCoachSystem.ts` using the official `@google/adk` library:

1. **VisionTelestratorAgent**:
   - Takes screen coordinates (`tapX`, `tapY`) or pixel buffers.
   - Computes target vectors, origin points, danger zones, and tactical motion arrows.
2. **MetaPatchNotesAgent**:
   - Fetches live subreddit metadata (`r/GlobalOffensive`, `r/EASportsFC`, `r/DotA2`, `r/reddeadredemption`) and Wikimedia game competitive logs.
3. **MicroMechanicsAgent**:
   - Extracts frame-timing windows, sub-tick input sequences, and key combinations.
4. **CounterPlayMistakeAgent**:
   - Performs root-cause failure analysis and synthesizes counter-play mechanics.

### Zero-Cost Fallback Guarantee
If `GEMINI_API_KEY` is not present, all 4 ADK tools execute their deterministic logic locally. Results are merged into an `adkIntel` telemetry packet in under 25ms without throwing network exceptions or consuming cloud quotas.

---

## 3. Data Schema & Firestore Collections

| Collection | Key Fields | Purpose |
| :--- | :--- | :--- |
| `users` | `uid`, `email`, `displayName`, `createdAt` | Base authentication record |
| `profiles` | `tier`, `rating`, `missions`, `clubName` | Public cross-game gamer card |
| `game_identities` | `gameId`, `handle`, `verified`, `rank` | Multi-game linked accounts (Steam, Riot, EA) |
| `match_histories` | `matchId`, `game`, `result`, `score`, `proofSha` | Cryptographically signed match logs |
| `leaderboards` | `gameId`, `ranks` (array of ratings) | Global competitive rankings |
| `ai_agent_logs` | `agentName`, `latencyMs`, `verdict`, `timestamp` | Audit trail for tactical AI operations |
| `user_settings` | `theme`, `preferredLanguage`, `soundVolume` | User preferences & local config |

---

## 4. Anti-Cheat & Forensic Evidence Pipeline

1. **Header Inspection**: `inspectImageBuffer` inspects bytes 0..24 for PNG signatures and JPEG SOF0/SOF2 segments.
2. **Metadata Sanitization**: Scans image chunks for signatures of editing software (`photoshop`, `canva`, `gimp`, `photopea`, `pixlr`).
3. **Cryptographic Proof**: Computes SHA-256 hash digests of evidence files and embeds them into immutable match records.
4. **High Court Arbitration**: Disputed matches are reviewed by the `HighCourtProsecutorAgent` with jury voting and escrow holdbacks.

---

## 5. Global Internationalization (i18n) & Bidirectional Layouts

- Supported Languages: 13 major world languages with strict English default.
- Bidirectional Engine: Automatically switches `document.documentElement.dir` between `ltr` and `rtl` based on the active language code.
- Zero Layout Breakage: Tailwind flex/grid containers utilize directional-agnostic or `rtl:` utility classes.
