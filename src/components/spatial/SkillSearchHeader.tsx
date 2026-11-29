import React, { useCallback, useEffect, useRef, useState } from 'react';
import { ArrowRight, Flame, Mic, Search, Sparkles, X } from 'lucide-react';
import { useLanguage } from '../../contexts/LanguageContext';
import { getCategoryLabel } from '../../utils/i18nEngine';
import type { LobbyCategoryChip } from '../../utils/lobbySkillCatalog';
import {
  getUserSearchPreferences,
  trackRecentGame,
  trackRecentQuery,
} from '../../utils/userSearchBehavior';

export interface SearchSuggestionItem {
  id: string;
  title: string;
  subtitle: string;
  type: string;
  game_id: string;
  game_name: string;
  score: number;
  match_type: 'exact' | 'prefix' | 'multi_token' | 'fuzzy' | 'semantic' | 'closest';
  badge: string;
  action_url?: string;
}

interface SkillSearchHeaderProps {
  searchQuery: string;
  onSearchChange: (value: string) => void;
  categories: LobbyCategoryChip[];
  activeCategoryId: string;
  onSelectCategory: (categoryId: string) => void;
  isListeningVoice: boolean;
  onToggleVoiceSearch: () => void;
  onSelectSuggestion?: (item: SearchSuggestionItem) => void;
  onMatchedGamesChange?: (matchedGameIds: string[]) => void;
}

export const SkillSearchHeader: React.FC<SkillSearchHeaderProps> = ({
  searchQuery,
  onSearchChange,
  categories,
  activeCategoryId,
  onSelectCategory,
  isListeningVoice,
  onToggleVoiceSearch,
  onSelectSuggestion,
  onMatchedGamesChange,
}) => {
  const { languageCode, isRtl, copy } = useLanguage();
  const [suggestions, setSuggestions] = useState<SearchSuggestionItem[]>([]);
  const [isDropdownOpen, setIsDropdownOpen] = useState<boolean>(false);
  const [narrowingStage, setNarrowingStage] = useState<string>('broad');
  const [matchType, setMatchType] = useState<string>('exact');
  const [suggestedCategory, setSuggestedCategory] = useState<string>('');
  const containerRef = useRef<HTMLDivElement>(null);
  const debounceTimerRef = useRef<NodeJS.Timeout | null>(null);

  // Dynamic progressive re-ordering of category chips based on search intent
  const sortedCategories = React.useMemo(() => {
    if (!suggestedCategory || suggestedCategory === 'all') return categories;
    return [...categories].sort((a, b) => {
      if (a.id === 'all') return -1;
      if (b.id === 'all') return 1;
      const aMatch = a.id.toLowerCase() === suggestedCategory.toLowerCase();
      const bMatch = b.id.toLowerCase() === suggestedCategory.toLowerCase();
      if (aMatch && !bMatch) return -1;
      if (bMatch && !aMatch) return 1;
      return 0;
    });
  }, [categories, suggestedCategory]);

  // Mobile-safe: do not vanish when keyboard dismisses or user taps chips
  useEffect(() => {
    const handlePointerOutside = (e: MouseEvent | TouchEvent) => {
      const target = e.target as HTMLElement | null;
      if (!target) return;
      if (containerRef.current && containerRef.current.contains(target)) {
        return;
      }
      const isGameChip = target.closest('[data-testid="game-switcher-bar"]');
      if (isGameChip) {
        return;
      }
      setIsDropdownOpen(false);
    };
    document.addEventListener('mousedown', handlePointerOutside);
    document.addEventListener('touchstart', handlePointerOutside, { passive: true });
    return () => {
      document.removeEventListener('mousedown', handlePointerOutside);
      document.removeEventListener('touchstart', handlePointerOutside);
    };
  }, []);

  // Fetch instant progressive suggestions with ~80ms debounce
  const fetchSuggestions = useCallback(
    (query: string) => {
      if (!query.trim()) {
        setSuggestions([]);
        setIsDropdownOpen(false);
        onMatchedGamesChange?.([]);
        setSuggestedCategory('');
        return;
      }

      const prefs = getUserSearchPreferences();
      const params = new URLSearchParams({
        q: query.trim(),
        preferred_games: prefs.preferredGames.join(','),
        platform: prefs.preferredPlatform,
        lang: languageCode,
        limit: '8',
      });

      fetch(`/api/v1/search/suggest?${params.toString()}`)
        .then((res) => (res.ok ? res.json() : null))
        .then((payload) => {
          if (payload && payload.success && payload.data) {
            const list = payload.data.suggestions || [];
            setSuggestions(list);
            setNarrowingStage(payload.data.funnel?.narrowing_stage || 'broad');
            setMatchType(payload.data.match_type || 'exact');
            setIsDropdownOpen(true);

            // Progressive game chip narrowing
            const matchedGames: string[] = payload.data.active_filters?.matched_games || [];
            if (matchedGames.length > 0) {
              onMatchedGamesChange?.(matchedGames);
            } else if (list.length > 0) {
              const gameIdsFromSuggestions = Array.from(
                new Set(list.map((s: SearchSuggestionItem) => s.game_id).filter(Boolean))
              ) as string[];
              onMatchedGamesChange?.(gameIdsFromSuggestions);
            }

            // Progressive category filter auto-sync & dynamic chip re-sorting
            const topCategory = payload.data.active_filters?.suggested_layer;
            if (topCategory && topCategory !== 'all') {
              setSuggestedCategory(topCategory);
              if (topCategory !== 'tactics') {
                const matchedChip = categories.find(
                  (c) => c.id.toLowerCase() === topCategory.toLowerCase()
                );
                if (matchedChip && matchedChip.id !== activeCategoryId) {
                  onSelectCategory(matchedChip.id);
                }
              }
            }
          }
        })
        .catch(() => {
          // Keep UI resilient on network hiccups
        });
    },
    [languageCode, categories, activeCategoryId, onSelectCategory, onMatchedGamesChange]
  );

  const handleInputChange = (val: string) => {
    onSearchChange(val);
    if (val.trim()) {
      setIsDropdownOpen(true);
    } else {
      setIsDropdownOpen(false);
      setSuggestions([]);
      onMatchedGamesChange?.([]);
    }
    if (debounceTimerRef.current) clearTimeout(debounceTimerRef.current);
    debounceTimerRef.current = setTimeout(() => {
      fetchSuggestions(val);
    }, 80);
  };

  const handleSuggestionClick = (item: SearchSuggestionItem) => {
    trackRecentGame(item.game_id);
    trackRecentQuery(item.title);
    onSearchChange(item.title);
    setIsDropdownOpen(false);
    if (onSelectSuggestion) {
      onSelectSuggestion(item);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') {
      if (suggestions.length > 0) {
        handleSuggestionClick(suggestions[0]);
      } else if (searchQuery.trim()) {
        trackRecentQuery(searchQuery.trim());
        setIsDropdownOpen(false);
      }
    } else if (e.key === 'Escape') {
      setIsDropdownOpen(false);
    }
  };

  const getBadgeStyle = (badgeType: string, isClosest: boolean) => {
    if (isClosest) {
      return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
    }
    const t = badgeType.toLowerCase();
    if (t.includes('game')) return 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40';
    if (t.includes('tactics') || t.includes('tactic'))
      return 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40';
    if (t.includes('input') || t.includes('btn') || t.includes('button'))
      return 'bg-purple-500/20 text-purple-300 border-purple-500/40';
    if (t.includes('map')) return 'bg-blue-500/20 text-blue-300 border-blue-500/40';
    return 'bg-white/10 text-white/80 border-white/20';
  };

  return (
    <section
      ref={containerRef}
      aria-label={copy.searchSkillsPlaceholder}
      data-testid="skill-search-header"
      className="relative w-full shrink-0 flex flex-col gap-2.5 z-50"
    >
      {/* Frosted-Glass Instant Skill Search Input */}
      <div
        dir={isRtl ? 'rtl' : 'ltr'}
        className="flex items-center gap-2 min-h-[44px] px-3.5 rounded-full bg-slate-950/60 backdrop-blur-2xl border border-white/15 focus-within:border-emerald-400/70 focus-within:shadow-[0_0_20px_rgba(16,185,129,0.25)] transition-all"
      >
        <Search className="w-4 h-4 text-emerald-400/80 shrink-0" aria-hidden="true" />
        <input
          type="search"
          value={searchQuery}
          onChange={(e) => handleInputChange(e.target.value)}
          onFocus={() => {
            if (searchQuery.trim()) {
              fetchSuggestions(searchQuery);
              setIsDropdownOpen(true);
            }
          }}
          onClick={() => {
            if (searchQuery.trim() && suggestions.length > 0) {
              setIsDropdownOpen(true);
            }
          }}
          onKeyDown={handleKeyDown}
          placeholder={copy.searchSkillsPlaceholder}
          aria-label={copy.searchSkillsPlaceholder}
          data-testid="skill-search-input"
          className="w-full bg-transparent text-[13px] font-medium text-white placeholder:text-white/55 focus:outline-none py-2"
        />

        {searchQuery.trim().length > 0 && (
          <button
            type="button"
            onClick={() => {
              onSearchChange('');
              setSuggestions([]);
              setIsDropdownOpen(false);
              onMatchedGamesChange?.([]);
            }}
            aria-label={copy.showAllSkills}
            data-testid="skill-search-clear-btn"
            className="w-7 h-7 rounded-full flex items-center justify-center text-white/65 hover:text-white hover:bg-white/10 transition cursor-pointer shrink-0"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        )}

        <button
          type="button"
          onClick={onToggleVoiceSearch}
          aria-label={copy.searchSkillsPlaceholder}
          data-testid="skill-voice-search-btn"
          className={`w-8 h-8 rounded-full flex items-center justify-center transition cursor-pointer shrink-0 ${
            isListeningVoice
              ? 'bg-emerald-500/25 text-emerald-300 border border-emerald-400/60 shadow-[0_0_12px_rgba(16,185,129,0.35)]'
              : 'text-white/75 hover:text-white hover:bg-white/10'
          }`}
        >
          <Mic className="w-4 h-4" />
        </button>
      </div>

      {/* Instant Progressive Autocomplete Dropdown (Zero Dead-End Guarantee) */}
      {isDropdownOpen && suggestions.length > 0 && (
        <div
          data-testid="search-suggestions-dropdown"
          dir={isRtl ? 'rtl' : 'ltr'}
          onMouseDown={(e) => e.preventDefault()}
          onTouchStart={(e) => e.stopPropagation()}
          className="absolute top-[52px] left-0 right-0 z-[100] bg-slate-950/98 backdrop-blur-3xl border border-white/20 rounded-2xl shadow-[0_20px_50px_rgba(0,0,0,0.95)] p-2 max-h-[50vh] sm:max-h-80 overflow-y-auto overscroll-contain space-y-1 animate-in fade-in zoom-in-95 duration-150"
        >
          {/* Funnel Status Pill */}
          <div
            data-testid="search-funnel-status"
            className="flex items-center justify-between px-3 py-1.5 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white/70"
          >
            <span className="flex items-center gap-1.5">
              {matchType === 'closest' ? (
                <Sparkles className="w-3.5 h-3.5 text-amber-400 animate-pulse" />
              ) : (
                <Flame className="w-3.5 h-3.5 text-emerald-400" />
              )}
              {matchType === 'closest'
                ? 'Closest Recommended Results (Zero Dead-End)'
                : narrowingStage === 'narrowed'
                ? `Progressive Match: ${suggestions.length} candidates`
                : `Suggested Matches: ${suggestions.length} items`}
            </span>
            <span className="text-[10px] text-white/45 uppercase tracking-wider font-mono">
              141 Games Indexed
            </span>
          </div>

          {/* Suggestion Rows */}
          {suggestions.map((item) => {
            const isClosest = item.match_type === 'closest';
            return (
              <button
                key={item.id}
                type="button"
                data-testid={`suggestion-row-${item.id}`}
                onPointerDown={(e) => {
                  e.preventDefault();
                  e.stopPropagation();
                  handleSuggestionClick(item);
                }}
                onClick={(e) => {
                  e.preventDefault();
                  e.stopPropagation();
                  handleSuggestionClick(item);
                }}
                className="w-full flex items-center justify-between p-2.5 rounded-xl hover:bg-white/10 text-left transition-colors cursor-pointer group border border-transparent hover:border-white/15 active:bg-white/15"
              >
                <div className="flex flex-col gap-0.5 min-w-0 pr-2">
                  <div className="flex items-center gap-2">
                    <span className="text-[13px] font-bold text-white group-hover:text-emerald-300 transition-colors truncate">
                      {item.title}
                    </span>
                    <span
                      className={`text-[10px] px-2 py-0.5 rounded-full font-bold uppercase tracking-wider border ${getBadgeStyle(
                        item.badge,
                        isClosest
                      )}`}
                    >
                      {item.badge}
                    </span>
                  </div>
                  <span className="text-[11px] text-white/55 truncate">{item.subtitle}</span>
                </div>
                <ArrowRight className="w-4 h-4 text-white/40 group-hover:text-white transition-all transform group-hover:translate-x-0.5 shrink-0" />
              </button>
            );
          })}
        </div>
      )}

      {/* 1-Tap Category Filter Chips */}
      <div
        role="tablist"
        aria-label={copy.searchSkillsPlaceholder}
        data-testid="skill-category-chips"
        dir={isRtl ? 'rtl' : 'ltr'}
        className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-0.5"
      >
        {sortedCategories.map((chip) => {
          const isActive = chip.id === activeCategoryId;
          const label = getCategoryLabel(chip.id, chip.labelFa, languageCode);
          return (
            <button
              key={chip.id}
              type="button"
              role="tab"
              aria-selected={isActive}
              data-testid={`category-chip-${chip.id}`}
              onClick={() => onSelectCategory(chip.id)}
              className={`shrink-0 whitespace-nowrap min-h-[32px] px-3 rounded-full text-[12px] font-bold backdrop-blur-xl transition-all duration-150 cursor-pointer border ${
                isActive
                  ? 'bg-white/90 text-slate-950 border-white shadow-[0_4px_14px_rgba(255,255,255,0.2)]'
                  : 'bg-slate-950/45 text-white/80 border-white/15 hover:bg-slate-900/65 hover:text-white'
              }`}
            >
              {label}
            </button>
          );
        })}
      </div>
    </section>
  );
};
