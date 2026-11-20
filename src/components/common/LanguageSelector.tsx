import React, { useState, useRef, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { Globe, Check, ChevronDown } from 'lucide-react';
import { SUPPORTED_LANGUAGES, type SupportedLanguage } from '../../i18n/config';

export const LanguageSelector: React.FC<{ compact?: boolean }> = ({ compact = false }) => {
  const { i18n } = useTranslation();
  const [isOpen, setIsOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  const currentLang = SUPPORTED_LANGUAGES.find((l) => l.code === (i18n.language?.split('-')[0] || 'en')) || SUPPORTED_LANGUAGES[0];

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (containerRef.current && !containerRef.current.contains(event.target as Node)) {
        setIsOpen(false);
      }
    }
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleSelectLanguage = (lang: SupportedLanguage) => {
    i18n.changeLanguage(lang.code);
    setIsOpen(false);
  };

  return (
    <div className="relative inline-block text-left z-50" ref={containerRef}>
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        data-testid="language-switcher-trigger"
        aria-label="Select Language"
        className="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-slate-900/80 hover:bg-slate-800/90 border border-white/15 text-slate-200 text-xs font-medium backdrop-blur-md transition-all shadow-sm focus:outline-none focus:ring-1 focus:ring-cyan-400"
      >
        <Globe className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
        <span className="text-sm shrink-0">{currentLang.flag}</span>
        {!compact && <span className="font-sans font-semibold tracking-wide hidden sm:inline">{currentLang.nativeName}</span>}
        <ChevronDown className={`w-3 h-3 text-slate-400 transition-transform ${isOpen ? 'rotate-180' : ''}`} />
      </button>

      {isOpen && (
        <div
          data-testid="language-dropdown-menu"
          className="absolute right-0 mt-1.5 w-52 max-h-72 overflow-y-auto rounded-2xl bg-slate-950/95 border border-white/20 p-1.5 shadow-[0_16px_36px_rgba(0,0,0,0.8)] backdrop-blur-2xl z-50 focus:outline-none scrollbar-thin scrollbar-thumb-white/20"
        >
          <div className="px-2.5 py-1 text-[10px] uppercase font-bold text-slate-400 tracking-wider">
            Select Language (Default: English)
          </div>
          {SUPPORTED_LANGUAGES.map((lang) => {
            const isSelected = lang.code === currentLang.code;
            return (
              <button
                key={lang.code}
                onClick={() => handleSelectLanguage(lang)}
                className={`w-full flex items-center justify-between px-2.5 py-2 text-xs rounded-xl transition-colors ${
                  isSelected
                    ? 'bg-cyan-500/20 text-cyan-300 font-semibold border border-cyan-500/30'
                    : 'text-slate-300 hover:bg-white/10 hover:text-white'
                }`}
              >
                <div className="flex items-center gap-2">
                  <span className="text-base">{lang.flag}</span>
                  <div className="flex flex-col text-left">
                    <span className="leading-tight">{lang.nativeName}</span>
                    <span className="text-[10px] text-slate-400">{lang.name}</span>
                  </div>
                </div>
                {isSelected && <Check className="w-3.5 h-3.5 text-cyan-400" />}
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
};
