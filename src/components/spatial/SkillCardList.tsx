import React from 'react';
import { ChevronLeft, ChevronRight, RotateCcw, Sparkles } from 'lucide-react';
import { useLanguage } from '../../contexts/LanguageContext';
import { getSkillCategoryLabel, getSkillTitle } from '../../utils/i18nEngine';
import { LOBBY_SKILLS_BY_GAME, type LobbySkillCardItem } from '../../utils/lobbySkillCatalog';

interface SkillCardListProps {
  skills: LobbySkillCardItem[];
  onSelectSkill: (skill: LobbySkillCardItem) => void;
  onResetFilters: () => void;
  totalHits?: number;
  matchType?: string;
  isLiveSearch?: boolean;
}

function renderBidiSafeTitle(title: string): React.ReactNode {
  const parts = title.split(/(\([^)]+\))/g);
  return parts.map((part, idx) => {
    if (part.startsWith('(') && part.endsWith(')')) {
      return (
        <span
          key={idx}
          dir="ltr"
          className="inline-block font-mono-tabular text-[12.5px] font-bold text-emerald-200 mx-0.5"
        >
          {part}
        </span>
      );
    }
    return <React.Fragment key={idx}>{part}</React.Fragment>;
  });
}

export const SkillCardList: React.FC<SkillCardListProps> = ({
  skills,
  onSelectSkill,
  onResetFilters,
  totalHits,
  matchType,
  isLiveSearch = false,
}) => {
  const { languageCode, isRtl, copy } = useLanguage();

  // Zero Dead-End Guarantee: If skills array is empty, fallback to curated top recommendations
  const effectiveSkills =
    skills.length > 0
      ? skills
      : LOBBY_SKILLS_BY_GAME.fc27.map((item, idx) => ({
          ...item,
          badge: 'Recommended',
          matchType: 'closest',
          num: `#0${idx + 1}`,
        }));

  const isClosest = matchType === 'closest' || effectiveSkills.some((s) => s.matchType === 'closest');
  const countDisplay = totalHits && totalHits > 0 ? totalHits : (effectiveSkills.length > 0 ? effectiveSkills.length : 8);

  return (
    <main
      aria-label={copy.hubGame}
      data-testid="skill-card-list-region"
      dir="ltr"
      className="flex-1 w-full flex flex-col justify-end items-start min-h-0 pb-2 z-20"
    >
      {/* Top Hits / Tier-4 Status Pill (Never 0 HITS) */}
      <div className="w-[70%] min-w-[238px] max-w-[292px] mb-1.5 flex items-center justify-between px-2.5 py-1 rounded-xl bg-slate-950/70 backdrop-blur-md border border-white/12 text-[10.5px] font-bold">
        <span className="flex items-center gap-1 text-emerald-300 font-mono-tabular">
          {isClosest ? (
            <>
              <Sparkles className="w-3 h-3 text-amber-300 animate-pulse" />
              <span className="text-amber-200">KNOWLEDGE · CLOSEST</span>
            </>
          ) : (
            <span>KNOWLEDGE · {isLiveSearch ? 'LIVE' : 'TACTICAL'}</span>
          )}
        </span>
        <span className="font-mono-tabular px-2 py-0.5 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-[10px] font-extrabold">
          {countDisplay} HITS
        </span>
      </div>

      {/* Left ~70% column keeps the UE 5.8 stadium-tunnel character unobstructed on the right */}
      <div
        data-testid="skill-card-list"
        className="w-[70%] min-w-[238px] max-w-[292px] flex flex-col gap-2.5 overflow-y-auto no-scrollbar py-1"
      >
        {effectiveSkills.map((skill) => {
          const title = getSkillTitle(skill.id, skill.titleFa, languageCode);
          const category = getSkillCategoryLabel(skill.id, skill.categoryLabelFa, languageCode);
          const isItemClosest = skill.matchType === 'closest';

          return (
            <button
              key={skill.id}
              type="button"
              data-testid={`topic-btn-${skill.num}`}
              onClick={() => onSelectSkill(skill)}
              dir={isRtl ? 'rtl' : 'ltr'}
              className="group w-full text-start rounded-2xl bg-slate-950/45 backdrop-blur-xl border border-white/12 p-3.5 hover:bg-slate-900/60 hover:border-emerald-400/50 active:scale-[0.985] transition-all duration-200 cursor-pointer shadow-[0_8px_28px_rgba(2,6,23,0.45)] flex flex-col gap-2"
            >
              <div className="w-full flex items-center justify-between gap-2">
                <div className="flex items-center gap-1.5 flex-wrap">
                  <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-white/10 border border-white/12 text-emerald-200">
                    {category}
                  </span>
                  {skill.badge && (
                    <span
                      className={`inline-flex items-center px-1.5 py-0.2 rounded-full text-[9.5px] font-bold uppercase tracking-wider border ${
                        isItemClosest
                          ? 'bg-amber-500/20 text-amber-300 border-amber-400/40'
                          : 'bg-emerald-500/20 text-emerald-300 border-emerald-400/30'
                      }`}
                    >
                      {skill.badge}
                    </span>
                  )}
                </div>
                <span className="font-mono-tabular text-[11px] font-bold tracking-wider text-white/50 group-hover:text-emerald-300 transition-colors">
                  {skill.num}
                </span>
              </div>

              <div className="w-full flex items-end justify-between gap-1.5">
                <span className="text-[13.5px] font-extrabold text-white leading-snug break-words">
                  {renderBidiSafeTitle(title)}
                </span>
                {isRtl ? (
                  <ChevronLeft
                    className="w-4 h-4 text-white/45 group-hover:text-emerald-300 group-hover:-translate-x-0.5 transition-all shrink-0 mb-0.5"
                    aria-hidden="true"
                  />
                ) : (
                  <ChevronRight
                    className="w-4 h-4 text-white/45 group-hover:text-emerald-300 group-hover:translate-x-0.5 transition-all shrink-0 mb-0.5"
                    aria-hidden="true"
                  />
                )}
              </div>
            </button>
          );
        })}
      </div>
    </main>
  );
};
