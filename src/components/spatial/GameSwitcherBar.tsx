import React from 'react';
import { useTranslation } from 'react-i18next';
import { ShieldCheck, Trophy, Users, LogIn, Sparkles } from 'lucide-react';
import { LOBBY_GAME_TABS, type LobbyGameId } from '../../utils/lobbySkillCatalog';
import { LanguageSelector } from '../common/LanguageSelector';
import type { AuthUserProfile } from '../../services/firebase';
import { getUserSearchPreferences } from '../../utils/userSearchBehavior';

export interface MatchingGameChip {
  id: string;
  label: string;
  realm?: string;
  accentHex?: string;
}

interface GameSwitcherBarProps {
  activeGameId: string;
  onSelectGame: (gameId: any) => void;
  onOpenTournamentHub: () => void;
  onOpenSocialClub: () => void;
  onOpenIdentityProfile?: () => void;
  currentUser?: AuthUserProfile | null;
  onOpenAuthModal?: () => void;
  matchingGames?: MatchingGameChip[];
}

export const GameSwitcherBar: React.FC<GameSwitcherBarProps> = ({
  activeGameId,
  onSelectGame,
  onOpenTournamentHub,
  onOpenSocialClub,
  onOpenIdentityProfile,
  currentUser,
  onOpenAuthModal,
  matchingGames = [],
}) => {
  const { t } = useTranslation();
  const prefs = getUserSearchPreferences();

  // Behavior-Aware Affinity Re-Sorting for standard tabs
  const sortedStandardTabs = [...LOBBY_GAME_TABS].sort((a, b) => {
    const aPref = prefs.preferredGames.indexOf(a.id);
    const bPref = prefs.preferredGames.indexOf(b.id);
    if (aPref !== -1 && bPref === -1) return -1;
    if (bPref !== -1 && aPref === -1) return 1;
    if (aPref !== -1 && bPref !== -1) return aPref - bPref;
    return 0;
  });

  return (
    <header className="w-full shrink-0 flex flex-col gap-2 z-30">
      {/* Top Global Utility Row: Brand + Language + Auth */}
      <div className="flex items-center justify-between gap-2 px-1">
        <div className="flex items-center gap-2">
          <span className="text-sm font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-blue-500 uppercase">
            AIGAMERIA
          </span>
          <span className="text-[10px] px-1.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono border border-cyan-500/30 font-bold">
            v2.6 PROD
          </span>
        </div>

        <div className="flex items-center gap-2">
          <LanguageSelector compact={false} />

          {onOpenAuthModal && (
            <button
              type="button"
              onClick={onOpenAuthModal}
              data-testid="auth-modal-trigger-btn"
              className="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-slate-900/80 hover:bg-slate-800/90 border border-white/15 text-slate-200 text-xs font-semibold backdrop-blur-md transition-all shadow-sm focus:outline-none focus:ring-1 focus:ring-cyan-400"
            >
              {currentUser ? (
                <>
                  <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  <span className="max-w-[80px] truncate text-emerald-300">
                    {currentUser.displayName || 'Agent'}
                  </span>
                </>
              ) : (
                <>
                  <LogIn className="w-3.5 h-3.5 text-cyan-400" />
                  <span className="hidden sm:inline">{t('auth.signIn')}</span>
                </>
              )}
            </button>
          )}
        </div>
      </div>

      {/* Primary Navigation Pills - Dynamically Narrowed & Re-Sorted */}
      <nav
        aria-label="Game Switcher and Hub Navigation"
        data-testid="game-switcher-bar"
        className="flex items-center gap-1.5 overflow-x-auto no-scrollbar py-0.5"
      >
        {/* Dynamic Matched Game Chips from Search / Suggestions (Elevated to Front) */}
        {matchingGames.map((mGame) => {
          const isActive = mGame.id.toLowerCase() === activeGameId.toLowerCase();
          return (
            <button
              key={`match-${mGame.id}`}
              type="button"
              data-testid={`game-pill-${mGame.id}`}
              aria-pressed={isActive}
              onClick={() => onSelectGame(mGame.id)}
              className={`shrink-0 whitespace-nowrap min-h-[36px] px-3 rounded-full text-[12px] font-extrabold tracking-wide backdrop-blur-xl transition-all duration-200 cursor-pointer border flex items-center gap-1 ${
                isActive
                  ? 'border-emerald-400/90 bg-emerald-500/25 text-white shadow-[0_0_16px_rgba(16,185,129,0.4)]'
                  : 'border-cyan-400/50 bg-cyan-950/40 text-cyan-200 hover:bg-cyan-900/60 hover:text-white'
              }`}
            >
              <Sparkles className="w-3 h-3 text-cyan-300 animate-pulse" />
              <span>{mGame.label}</span>
            </button>
          );
        })}

        {/* Standard Lobby Game Tabs (Filtered / Prioritized) */}
        {sortedStandardTabs.map((tab) => {
          // If already in matching games, don't duplicate
          if (matchingGames.some((m) => m.id.toLowerCase() === tab.id.toLowerCase())) {
            return null;
          }
          const isActive = tab.id === activeGameId;
          return (
            <button
              key={tab.id}
              type="button"
              data-testid={`game-pill-${tab.id}`}
              aria-pressed={isActive}
              onClick={() => onSelectGame(tab.id)}
              className={`shrink-0 whitespace-nowrap min-h-[36px] px-2.5 sm:px-3 rounded-full text-[12px] font-bold tracking-wide backdrop-blur-xl transition-all duration-200 cursor-pointer border ${
                isActive
                  ? 'border-emerald-400/70 bg-emerald-500/20 text-white shadow-[0_0_16px_rgba(16,185,129,0.3)]'
                  : 'border-white/15 bg-slate-950/45 text-white/80 hover:bg-slate-900/65 hover:text-white'
              }`}
            >
              {tab.label}
            </button>
          );
        })}

        {onOpenIdentityProfile && (
          <button
            key="spatial-identity"
            type="button"
            data-testid="open-spatial-identity-top-btn"
            onClick={onOpenIdentityProfile}
            className="shrink-0 whitespace-nowrap min-h-[36px] px-2.5 sm:px-3 rounded-full text-[11.5px] font-bold backdrop-blur-xl transition-all duration-200 cursor-pointer border border-sky-300/45 bg-slate-950/55 text-sky-100 hover:border-sky-300/80 hover:bg-sky-500/20 hover:text-white inline-flex items-center gap-1"
          >
            <ShieldCheck className="w-3.5 h-3.5 text-sky-300 shrink-0" />
            <span>Spatial ID</span>
          </button>
        )}

        <button
          key="tournament-hub"
          type="button"
          data-testid="open-tournament-hub-top-btn"
          onClick={onOpenTournamentHub}
          className="shrink-0 whitespace-nowrap min-h-[36px] px-2.5 sm:px-3 rounded-full text-[11.5px] font-bold backdrop-blur-xl transition-all duration-200 cursor-pointer border border-amber-400/40 bg-slate-950/55 text-amber-200 hover:border-amber-300/70 hover:bg-amber-500/15 hover:text-white inline-flex items-center gap-1"
        >
          <Trophy className="w-3.5 h-3.5 text-amber-300 shrink-0" />
          <span>{t('dock.tournaments')}</span>
        </button>

        <button
          key="social-club"
          type="button"
          data-testid="open-gta-social-top-btn"
          onClick={onOpenSocialClub}
          className="shrink-0 whitespace-nowrap min-h-[36px] px-2.5 sm:px-3 rounded-full text-[11.5px] font-bold backdrop-blur-xl transition-all duration-200 cursor-pointer border border-white/15 bg-slate-950/45 text-cyan-200 hover:border-cyan-400/50 hover:bg-cyan-500/15 hover:text-white inline-flex items-center gap-1"
        >
          <Users className="w-3.5 h-3.5 text-cyan-300 shrink-0" />
          <span>{t('dock.socialArena')}</span>
        </button>
      </nav>
    </header>
  );
};
