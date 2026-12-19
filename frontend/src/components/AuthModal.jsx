import React, { useState } from 'react';
import { 
  X, 
  Sprout, 
  Mail, 
  Lock, 
  Eye, 
  EyeOff, 
  Sparkles, 
  ArrowRight, 
  ShieldCheck, 
  Building
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useLanguage } from '../context/LanguageContext';

export const AuthModal = () => {
  const { isAuthModalOpen, closeAuthModal, login, loginOAuth, demoLogin } = useAuth();
  const { lang, t } = useLanguage();

  const [mode, setMode] = useState('signin'); // 'signin' | 'signup'
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [institution, setInstitution] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  if (!isAuthModalOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!email || !password) return;
    setIsLoading(true);
    setTimeout(() => {
      login(email, password);
      setIsLoading(false);
    }, 600);
  };

  const handleOAuth = (provider) => {
    setIsLoading(true);
    setTimeout(() => {
      loginOAuth(provider);
      setIsLoading(false);
    }, 500);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6 overflow-y-auto">
      {/* Dimmed Backdrop */}
      <div
        onClick={closeAuthModal}
        className="fixed inset-0 bg-slate-950/80 backdrop-blur-md transition-opacity"
      />

      {/* Glassmorphism Card */}
      <div className="relative w-full max-w-md overflow-hidden rounded-3xl border border-slate-800/90 bg-slate-900/80 p-6 sm:p-8 shadow-2xl backdrop-blur-2xl transition-all">
        {/* Neon Ambient Glow */}
        <div className="pointer-events-none absolute -top-24 -left-24 h-48 w-48 rounded-full bg-emerald-500/20 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-24 -right-24 h-48 w-48 rounded-full bg-emerald-500/15 blur-3xl" />

        {/* Close Button */}
        <button
          onClick={closeAuthModal}
          className="absolute right-4 top-4 rounded-xl p-2 text-slate-400 transition-colors hover:bg-slate-800 hover:text-white"
        >
          <X className="h-5 w-5" />
        </button>

        {/* Brand Icon & Header */}
        <div className="mb-6 text-center">
          <div className="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-2xl bg-gradient-to-br from-emerald-400 to-emerald-600 p-0.5 shadow-neon">
            <div className="flex h-full w-full items-center justify-center rounded-[14px] bg-slate-950">
              <Sprout className="h-6 w-6 text-emerald-400" />
            </div>
          </div>
          <h2 className="font-heading text-xl font-bold tracking-tight text-white sm:text-2xl">
            {t('authTitle')}
          </h2>
          <p className="mt-1 text-xs text-slate-400 leading-relaxed">
            {t('authSubtitle')}
          </p>
        </div>

        {/* Tab Switcher: Sign In vs Sign Up */}
        <div className="mb-6 flex rounded-xl border border-slate-800 bg-slate-950/60 p-1">
          <button
            type="button"
            onClick={() => setMode('signin')}
            className={`flex-1 rounded-lg py-2 text-xs font-bold transition-all ${
              mode === 'signin'
                ? 'bg-emerald-500 text-slate-950 shadow-neon'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            {t('signInTab')}
          </button>
          <button
            type="button"
            onClick={() => setMode('signup')}
            className={`flex-1 rounded-lg py-2 text-xs font-bold transition-all ${
              mode === 'signup'
                ? 'bg-emerald-500 text-slate-950 shadow-neon'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            {t('signUpTab')}
          </button>
        </div>

        {/* Quick Demo Login Option */}
        <button
          type="button"
          onClick={demoLogin}
          className="mb-5 flex w-full items-center justify-center gap-2 rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-2.5 text-xs font-semibold text-emerald-300 shadow-sm transition-all hover:bg-emerald-500/20 hover:border-emerald-500/60"
        >
          <Sparkles className="h-4 w-4 text-emerald-400" />
          <span>{t('demoLoginBtn')}</span>
        </button>

        {/* Auth Form */}
        <form onSubmit={handleSubmit} className="space-y-3.5">
          {mode === 'signup' && (
            <>
              <div>
                <label className="block mb-1 text-[11px] font-semibold text-slate-300">
                  {t('nameLabel')}
                </label>
                <div className="relative">
                  <Building className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />
                  <input
                    type="text"
                    required
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    placeholder="e.g. Dr. Rajesh Sharma, ICAR"
                    className="w-full rounded-xl border border-slate-800 bg-slate-950/70 py-2.5 pl-10 pr-4 text-xs text-slate-100 placeholder-slate-500 transition-all focus:border-emerald-500 focus:outline-none focus:ring-1 focus:ring-emerald-500"
                  />
                </div>
              </div>
            </>
          )}

          <div>
            <label className="block mb-1 text-[11px] font-semibold text-slate-300">
              {t('emailLabel')}
            </label>
            <div className="relative">
              <Mail className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="agronomist@research.org"
                className="w-full rounded-xl border border-slate-800 bg-slate-950/70 py-2.5 pl-10 pr-4 text-xs text-slate-100 placeholder-slate-500 transition-all focus:border-emerald-500 focus:outline-none focus:ring-1 focus:ring-emerald-500"
              />
            </div>
          </div>

          <div>
            <label className="block mb-1 text-[11px] font-semibold text-slate-300">
              {t('passwordLabel')}
            </label>
            <div className="relative">
              <Lock className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />
              <input
                type={showPassword ? 'text' : 'password'}
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••••••"
                className="w-full rounded-xl border border-slate-800 bg-slate-950/70 py-2.5 pl-10 pr-10 text-xs text-slate-100 placeholder-slate-500 transition-all focus:border-emerald-500 focus:outline-none focus:ring-1 focus:ring-emerald-500"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-500 hover:text-slate-300"
              >
                {showPassword ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
              </button>
            </div>
          </div>

          <button
            type="submit"
            disabled={isLoading}
            className="mt-2 flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-emerald-500 to-emerald-600 py-2.5 text-xs font-bold text-slate-950 shadow-neon transition-all hover:from-emerald-400 hover:to-emerald-500 disabled:opacity-50"
          >
            {isLoading ? (
              <span className="inline-block h-4 w-4 animate-spin rounded-full border-2 border-slate-950 border-t-transparent" />
            ) : (
              <>
                <span>{mode === 'signin' ? t('signInTab') : t('signUpTab')}</span>
                <ArrowRight className="h-4 w-4" />
              </>
            )}
          </button>
        </form>

        {/* Divider */}
        <div className="my-5 flex items-center gap-3">
          <div className="h-px flex-1 bg-slate-800" />
          <span className="text-[10px] uppercase font-bold text-slate-500">
            {t('continueWith')}
          </span>
          <div className="h-px flex-1 bg-slate-800" />
        </div>

        {/* OAuth Buttons (Google, Microsoft, Apple) */}
        <div className="grid grid-cols-3 gap-2.5">
          {/* Google */}
          <button
            type="button"
            onClick={() => handleOAuth('google')}
            className="flex items-center justify-center gap-2 rounded-xl border border-slate-800 bg-slate-950/60 p-2.5 text-xs font-medium text-slate-300 transition-colors hover:border-slate-700 hover:bg-slate-800"
            title={t('googleOAuth')}
          >
            <svg className="h-4 w-4" viewBox="0 0 24 24">
              <path
                fill="#EA4335"
                d="M12 5c1.7 0 3 .6 4 1.5l3-3C17.2 1.8 14.8 1 12 1 7.5 1 3.7 3.6 1.9 7.3l3.7 2.9C6.5 7.3 9 5 12 5z"
              />
              <path
                fill="#4285F4"
                d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.8-2.4 3.7l3.7 2.9c2.2-2 3.7-5 3.7-8.8z"
              />
              <path
                fill="#FBBC05"
                d="M5.6 14.8c-.3-.8-.4-1.8-.4-2.8s.2-2 .5-2.8L1.9 6.3C.7 8.7 0 11.3 0 14s.7 5.3 1.9 7.7l3.7-2.9z"
              />
              <path
                fill="#34A853"
                d="M12 23c3.2 0 6-1.1 8-3l-3.7-2.9c-1.1.7-2.5 1.2-4.3 1.2-3 0-5.5-2.3-6.4-5.2L1.9 16C3.7 19.7 7.5 23 12 23z"
              />
            </svg>
            <span className="hidden sm:inline">Google</span>
          </button>

          {/* Microsoft */}
          <button
            type="button"
            onClick={() => handleOAuth('microsoft')}
            className="flex items-center justify-center gap-2 rounded-xl border border-slate-800 bg-slate-950/60 p-2.5 text-xs font-medium text-slate-300 transition-colors hover:border-slate-700 hover:bg-slate-800"
            title={t('microsoftOAuth')}
          >
            <svg className="h-4 w-4" viewBox="0 0 23 23">
              <path fill="#f35325" d="M1 1h10v10H1z" />
              <path fill="#81bc06" d="M12 1h10v10H12z" />
              <path fill="#05a6f0" d="M1 12h10v10H1z" />
              <path fill="#ffba08" d="M12 12h10v10H12z" />
            </svg>
            <span className="hidden sm:inline">Microsoft</span>
          </button>

          {/* Apple */}
          <button
            type="button"
            onClick={() => handleOAuth('apple')}
            className="flex items-center justify-center gap-2 rounded-xl border border-slate-800 bg-slate-950/60 p-2.5 text-xs font-medium text-slate-300 transition-colors hover:border-slate-700 hover:bg-slate-800"
            title={t('appleOAuth')}
          >
            <svg className="h-4 w-4 fill-white" viewBox="0 0 170 170">
              <path d="M150.37 130.25c-2.45 5.66-5.35 10.87-8.71 15.66-4.58 6.53-8.33 11.05-11.22 13.56-4.48 4.12-9.28 6.23-14.42 6.35-3.69 0-8.14-1.05-13.32-3.18-5.19-2.12-9.97-3.17-14.34-3.17-4.58 0-9.49 1.05-14.75 3.17-5.26 2.13-9.5 3.24-12.74 3.35-4.35.13-9.16-1.9-14.42-6.08-3.69-3.08-7.7-7.92-12.04-14.52-6.54-9.91-11.83-21.68-15.89-35.32-4.06-13.63-6.09-26.1-6.09-37.4 0-14.53 3.59-26.68 10.78-36.46 7.18-9.78 16.32-14.75 27.42-14.91 5.37 0 11.21 1.48 17.51 4.43 6.3 2.96 10.3 4.49 11.99 4.61 1.48-.12 5.76-1.74 12.83-4.85 7.07-3.11 12.98-4.51 17.73-4.22 13.68.83 24.37 5.77 32.06 14.81-12.03 7.28-17.9 17.15-17.62 29.61.27 10.02 4.13 18.25 11.58 24.69 7.45 6.44 16.14 10.08 26.08 10.92-2.11 6.4-4.81 12.8-8.1 19.2zM119.22 31.84c0-7.39 2.65-14.35 7.96-20.89 5.3-6.54 11.84-10.46 19.61-11.77.22 1.34.33 2.62.33 3.84 0 7.33-2.73 14.33-8.19 21.01-5.46 6.68-12.18 10.65-20.17 11.9-.33-1.34-.54-2.7-.54-4.09z" />
            </svg>
            <span className="hidden sm:inline">Apple</span>
          </button>
        </div>

        {/* Security Assurance Badge */}
        <div className="mt-6 flex items-center justify-center gap-1.5 text-[11px] text-slate-500">
          <ShieldCheck className="h-3.5 w-3.5 text-emerald-400" />
          <span>AES-256 Encrypted Agricultural Data Protocol</span>
        </div>
      </div>
    </div>
  );
};
