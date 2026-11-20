import React from 'react';
import { useTranslation } from 'react-i18next';
import { ShieldCheck, Trophy, Users, User, LogIn } from 'lucide-react';
import { LOBBY_GAME_TABS, type LobbyGameId } from '../../utils/lobbySkillCatalog';
import { LanguageSelector } from '../common/LanguageSelector';
import type { AuthUserProfile } from '../../services/firebase';

interface GameSwitcherBarProps {
  activeGameId: LobbyGameId;
  onSelectGame: (gameId: LobbyGameId) => void;
  onOpenTournamentHub: () => void;
  onOpenSocialClub: () => void;
  onOpenIdentityProfile?: () => void;
  currentUser?: AuthUserProfile | null;
  onOpenAuthModal?: () => void;
}

export const GameSwitcherBar: React.FC<GameSwitcherBarProps> = ({
  activeGameId,
  onSelectGame,
  onOpenTournamentHub,
  onOpenSocialClub,
  onOpenIdentityProfile,
  currentUser,
  onOpenAuthModal,
}) => {
  const { t } = useTranslation();

  return (
    <header className="w-full shrink-0 flex flex-col gap-2">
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

      {/* Primary Navigation Pills */}
      <nav
        aria-label="Game Switcher and Hub Navigation"
        data-testid="game-switcher-bar"
        className="flex items-center justify-between gap-1.5 overflow-x-auto no-scrollbar py-0.5"
      >
        {LOBBY_GAME_TABS.map((tab) => {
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
