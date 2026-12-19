import React, { useState, useRef, useEffect } from 'react';
import { 
  Sprout, 
  Search, 
  Bell, 
  Globe, 
  ChevronDown, 
  Menu, 
  X, 
  CheckCircle2, 
  AlertTriangle, 
  User, 
  LogOut, 
  Settings,
  Sparkles,
  Activity,
  Wifi,
  WifiOff
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';
import { popularCrops, fruitsCatalog, vegetablesCatalog, fieldCropsCatalog } from '../data/agriData';
import { api } from '../services/api';

export const Navbar = ({ currentScreen, onNavigate, onSelectPlant, onToggleMobileSidebar }) => {
  const { lang, toggleLanguage, t } = useLanguage();
  const { user, openAuthModal, logout } = useAuth();

  const [searchQuery, setSearchQuery] = useState('');
  const [isSearchOpen, setIsSearchOpen] = useState(false);
  const [isNotificationsOpen, setIsNotificationsOpen] = useState(false);
  const [isProfileOpen, setIsProfileOpen] = useState(false);
  const [serverStatus, setServerStatus] = useState('checking'); // 'online' | 'offline' | 'checking'
  const [serverInfo, setServerInfo] = useState(null);

  useEffect(() => {
    let isMounted = true;
    const checkServer = async () => {
      try {
        const res = await api.checkHealth();
        if (isMounted) {
          if (res && res.status === 'healthy') {
            setServerStatus('online');
            setServerInfo(res);
          } else {
            setServerStatus('offline');
          }
        }
      } catch {
        if (isMounted) setServerStatus('offline');
      }
    };

    checkServer();
    const interval = setInterval(checkServer, 8000);
    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  const searchRef = useRef(null);
  const notifRef = useRef(null);
  const profileRef = useRef(null);

  // Dynamic search placeholder based on screenshot
  const searchPlaceholder = currentScreen === 'fruits' 
    ? (lang === 'hi' ? 'फल खोजें (उदा. सेब, आम, केला)...' : 'Search fruits (e.g., apple, mango, banana)...')
    : currentScreen === 'vegetables'
    ? (lang === 'hi' ? 'सब्जियां खोजें (उदा. टमाटर, आलू, प्याज)...' : 'Search vegetables (e.g. tomato, potato, onion)...')
    : currentScreen === 'crops'
    ? (lang === 'hi' ? 'फसलें खोजें (उदा. गेहूं, धान, मक्का)...' : 'Search crops (e.g., wheat, rice, corn...)')
    : (lang === 'hi' ? 'फसलें, रोग, या उपचार खोजें...' : 'Search for crops, diseases, or treatments...');

  // Combine items for autocomplete
  const allSearchable = [
    ...popularCrops.map(c => ({ ...c, category: 'popular' })),
    ...fruitsCatalog.map(f => ({ ...f, category: 'fruits' })),
    ...vegetablesCatalog.map(v => ({ ...v, category: 'vegetables' })),
    ...fieldCropsCatalog.map(cr => ({ ...cr, category: 'crops' }))
  ];

  const searchResults = searchQuery.trim() === '' ? [] : allSearchable.filter((item) => {
    const q = searchQuery.toLowerCase();
    return (
      item.name.toLowerCase().includes(q) ||
      (item.nameHi && item.nameHi.includes(q)) ||
      (item.desc && item.desc.toLowerCase().includes(q)) ||
      (item.diseases && item.diseases.some(d => d.toLowerCase().includes(q)))
    );
  }).slice(0, 6);

  useEffect(() => {
    const handleClickOutside = (e) => {
      if (searchRef.current && !searchRef.current.contains(e.target)) {
        setIsSearchOpen(false);
      }
      if (notifRef.current && !notifRef.current.contains(e.target)) {
        setIsNotificationsOpen(false);
      }
      if (profileRef.current && !profileRef.current.contains(e.target)) {
        setIsProfileOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  return (
    // CHANGED: Light theme header border and background
    <header className="sticky top-0 z-40 w-full border-b border-gray-200 bg-white/90 backdrop-blur-xl">
      <div className="mx-auto flex h-16 max-w-[1700px] items-center justify-between px-4 sm:px-6 lg:px-8">
        
        {/* Left: Mobile Toggle & Brand Logo */}
        <div className="flex items-center gap-4">
          <button 
            onClick={onToggleMobileSidebar}
            // CHANGED: Mobile menu button to light theme
            className="flex h-9 w-9 items-center justify-center rounded-lg border border-gray-200 bg-gray-50 text-slate-600 hover:text-emerald-600 lg:hidden"
            aria-label="Toggle navigation"
          >
            <Menu className="h-5 w-5" />
          </button>

          <button 
            onClick={() => onNavigate('home')}
            className="flex items-center gap-3 text-left focus:outline-none group"
          >
            {/* CHANGED: Logo Icon Box to light theme */}
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-600 shadow-sm transition-transform group-hover:scale-105">
              <Sprout className="h-5 w-5 text-emerald-600" />
            </div>
            <div>
              <div className="flex items-center gap-1.5">
                {/* CHANGED: Logo Text to Dark */}
                <span className="font-heading text-lg font-bold tracking-tight text-slate-900">
                  AgroSense <span className="text-emerald-600">AI</span>
                </span>
              </div>
              {/* CHANGED: Tagline text lighter grey */}
              <p className="text-[10px] text-slate-500 font-medium tracking-wide">
                {lang === 'hi' ? 'खेत से बेहतर कल की ओर' : 'From Farm to a Healthier Future'}
              </p>
            </div>
          </button>
        </div>

        {/* Center: Global Search Bar */}
        <div ref={searchRef} className="relative mx-4 hidden md:block md:w-80 lg:w-[460px]">
          <div className="relative">
            <Search className="pointer-events-none absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setIsSearchOpen(true);
              }}
              onFocus={() => setIsSearchOpen(true)}
              placeholder={searchPlaceholder}
              // CHANGED: Search Input to light theme
              className="w-full rounded-xl border border-gray-200 bg-gray-50 py-2.5 pl-10 pr-10 text-xs text-slate-900 placeholder-slate-400 backdrop-blur-md transition-all focus:border-emerald-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-emerald-500/20"
            />
            {searchQuery && (
              <button
                onClick={() => setSearchQuery('')}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600"
              >
                <X className="h-3.5 w-3.5" />
              </button>
            )}
          </div>

          {/* Autocomplete Search Dropdown */}
          {isSearchOpen && searchQuery.trim() !== '' && (
            // CHANGED: Dropdown container to light theme
            <div className="absolute left-0 right-0 mt-2 max-h-80 overflow-y-auto rounded-xl border border-gray-200 bg-white p-2 shadow-xl z-50">
              {searchResults.length === 0 ? (
                <div className="p-3 text-center text-xs text-slate-500">
                  {lang === 'hi' ? 'कोई परिणाम नहीं मिला' : 'No matching crop, disease, or treatment found.'}
                </div>
              ) : (
                <div className="space-y-1">
                  {searchResults.map((item, idx) => (
                    <button
                      key={idx}
                      onClick={() => {
                        if (item.category === 'fruits') onNavigate('fruits');
                        else if (item.category === 'vegetables') onNavigate('vegetables');
                        else if (item.category === 'crops') onNavigate('crops');
                        else onNavigate('detection');
                        setSearchQuery('');
                        setIsSearchOpen(false);
                      }}
                      // CHANGED: Hover state for search items
                      className="flex w-full items-center gap-3 rounded-lg p-2 text-left transition-colors hover:bg-gray-50"
                    >
                      <img
                        src={item.image || item.leafThumbnail}
                        alt={item.name}
                        className="h-9 w-9 rounded-md object-cover border border-gray-200"
                      />
                      <div className="flex-1 overflow-hidden">
                        {/* CHANGED: Text color for search items */}
                        <div className="truncate text-xs font-semibold text-slate-800">
                          {lang === 'hi' ? item.nameHi : item.name}
                        </div>
                        <div className="truncate text-[10px] text-emerald-600 font-medium">
                          {item.desc ? item.desc : (item.diseases ? item.diseases.join(', ') : 'Popular Agricultural Crop')}
                        </div>
                      </div>
                    </button>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>

        {/* Right: Server Status, Language Toggle, Notifications, User Profile */}
        <div className="flex items-center gap-2.5 sm:gap-3">
          
          {/* Live Backend Server Status Indicator */}
          <div className="relative group flex items-center">
            <div 
              className={`flex items-center gap-1.5 rounded-full px-2.5 py-1 text-[11px] font-semibold border transition-all cursor-default shadow-xs ${
                serverStatus === 'online'
                  ? 'border-emerald-200 bg-emerald-50 text-emerald-800 hover:bg-emerald-100/80'
                  : serverStatus === 'checking'
                  ? 'border-amber-200 bg-amber-50 text-amber-800'
                  : 'border-rose-200 bg-rose-50 text-rose-800'
              }`}
              title="Backend Server Status"
            >
              <span className="relative flex h-2 w-2">
                {serverStatus === 'online' && (
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                )}
                <span className={`relative inline-flex rounded-full h-2 w-2 ${
                  serverStatus === 'online' ? 'bg-emerald-500' : serverStatus === 'checking' ? 'bg-amber-500' : 'bg-rose-500'
                }`}></span>
              </span>
              <span className="font-mono text-[10px] sm:text-[11px]">
                {serverStatus === 'online' 
                  ? (lang === 'hi' ? 'सर्वर सक्रिय' : 'Server Online') 
                  : serverStatus === 'checking'
                  ? (lang === 'hi' ? 'कनेक्टिंग...' : 'Connecting...')
                  : (lang === 'hi' ? 'सर्वर बंद है' : 'Server Offline')}
              </span>
            </div>
            
            {/* Interactive Status Tooltip */}
            <div className="absolute top-full right-0 mt-2 hidden group-hover:block w-52 rounded-2xl border border-gray-200 bg-white p-3 text-[11px] shadow-xl z-50">
              <div className="flex items-center justify-between border-b border-gray-100 pb-1.5 mb-2 font-bold text-slate-800">
                <span className="flex items-center gap-1">
                  <Activity className="h-3.5 w-3.5 text-emerald-600" />
                  <span>FastAPI Backend</span>
                </span>
                <span className={`rounded-md px-1.5 py-0.5 text-[9px] font-extrabold uppercase ${
                  serverStatus === 'online' ? 'bg-emerald-100 text-emerald-800' : 'bg-rose-100 text-rose-800'
                }`}>
                  {serverStatus === 'online' ? 'Connected' : 'Disconnected'}
                </span>
              </div>
              <div className="space-y-1 text-slate-500 text-[10px] font-mono">
                <div className="flex justify-between">
                  <span>Host:</span>
                  <span className="text-slate-800 font-semibold">127.0.0.1:8000</span>
                </div>
                <div className="flex justify-between">
                  <span>API Docs:</span>
                  <a 
                    href="http://127.0.0.1:8000/docs" 
                    target="_blank" 
                    rel="noreferrer" 
                    className="text-emerald-600 hover:underline font-semibold"
                  >
                    /docs (Swagger)
                  </a>
                </div>
                <div className="flex justify-between">
                  <span>Health:</span>
                  <span className="text-emerald-700 font-semibold">{serverInfo?.status || 'OK'}</span>
                </div>
              </div>
            </div>
          </div>

          {/* Global Language Toggle Switch */}
          <button
            onClick={toggleLanguage}
            id="lang-toggle-btn"
            className="flex items-center gap-1.5 rounded-full border border-gray-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 shadow-sm transition-all hover:border-emerald-500/50 hover:bg-gray-50 focus:outline-none"
            title="Toggle between English and Hindi"
          >
            <Globe className="h-3.5 w-3.5 text-emerald-500" />
            <div className="flex items-center gap-1 font-mono text-[11px]">
              <span className={lang === 'en' ? 'font-bold text-emerald-600' : 'text-slate-400'}>EN</span>
              <span className="text-gray-300">|</span>
              <span className={lang === 'hi' ? 'font-bold text-emerald-600' : 'text-slate-400'}>हिन्दी</span>
            </div>
          </button>

          {/* Notification Bell */}
          <div ref={notifRef} className="relative">
            <button
              onClick={() => setIsNotificationsOpen(!isNotificationsOpen)}
              // CHANGED: Notification button to light theme
              className="relative flex h-9 w-9 items-center justify-center rounded-xl border border-gray-200 bg-white text-slate-600 transition-colors hover:border-emerald-500/50 hover:text-emerald-600 focus:outline-none"
              aria-label="View notifications"
            >
              <Bell className="h-4 w-4" />
              <span className="absolute top-2 right-2 h-2 w-2 rounded-full bg-emerald-500 ring-2 ring-white" />
            </button>

            {isNotificationsOpen && (
              // CHANGED: Notification dropdown to light theme
              <div className="absolute right-0 mt-2 w-80 rounded-2xl border border-gray-200 bg-white p-4 shadow-xl z-50">
                <div className="mb-3 flex items-center justify-between border-b border-gray-100 pb-2">
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-800">
                    {lang === 'hi' ? 'अलर्ट व सूचनाएं' : 'Farm Alerts'}
                  </span>
                  <span className="rounded-full bg-emerald-50 px-2 py-0.5 text-[10px] font-semibold text-emerald-600">
                    3 New
                  </span>
                </div>
                <div className="space-y-2 text-xs">
                  <div className="rounded-xl border border-gray-100 bg-gray-50 p-2.5">
                    <p className="font-semibold text-slate-800">Early Blight Alert: High Humidity</p>
                    <p className="text-[11px] text-slate-500 mt-0.5">Check Solanaceae crops for concentric leaf lesions.</p>
                  </div>
                  <div className="rounded-xl border border-gray-100 bg-gray-50 p-2.5">
                    <p className="font-semibold text-slate-800">Weather Notice: Rain in 24 Hours</p>
                    <p className="text-[11px] text-slate-500 mt-0.5">Apply protective fungicides before downpour.</p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* User Profile Card */}
          <div ref={profileRef} className="relative">
            <button
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              // CHANGED: Profile button to light theme
              className="flex items-center gap-2.5 rounded-full border border-gray-200 bg-white py-1 pl-1 pr-3 shadow-sm transition-all hover:border-emerald-500/40 hover:bg-gray-50 focus:outline-none"
            >
              <div className="flex h-8 w-8 items-center justify-center rounded-full bg-emerald-500 font-bold text-xs text-white">
                MK
              </div>
              <div className="hidden sm:block text-left">
                <div className="text-xs font-semibold text-slate-800 leading-tight">
                  Manoj Kumar
                </div>
                <div className="text-[10px] text-slate-500">
                  {lang === 'hi' ? 'किसान | स्मार्ट कृषि' : 'Farmer | Grow Smarter'}
                </div>
              </div>
              <ChevronDown className="h-3 w-3 text-slate-400" />
            </button>

            {isProfileOpen && (
              // CHANGED: Profile dropdown to light theme
              <div className="absolute right-0 mt-2 w-64 rounded-2xl border border-gray-200 bg-white p-3 shadow-xl z-50">
                <div className="border-b border-gray-100 pb-3 flex items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-full bg-emerald-500 font-bold text-sm text-white">
                    MK
                  </div>
                  <div>
                    <h4 className="text-xs font-bold text-slate-800">Manoj Kumar</h4>
                    <p className="text-[11px] text-slate-500">farmer@agrosense.ai</p>
                    <span className="mt-1 inline-block rounded bg-emerald-50 px-1.5 py-0.5 text-[9px] font-semibold text-emerald-600">
                      Verified Farmer Account
                    </span>
                  </div>
                </div>
                <div className="mt-2 space-y-1">
                  <button
                    onClick={() => {
                      onNavigate('settings');
                      setIsProfileOpen(false);
                    }}
                    // CHANGED: Dropdown items hover states
                    className="flex w-full items-center gap-2 rounded-lg px-2.5 py-2 text-xs text-slate-600 hover:bg-gray-50 hover:text-emerald-600"
                  >
                    <Settings className="h-3.5 w-3.5" />
                    <span>{lang === 'hi' ? 'सेटिंग्स व प्रोफ़ाइल' : 'Account Settings'}</span>
                  </button>
                  <button
                    onClick={() => {
                      openAuthModal();
                      setIsProfileOpen(false);
                    }}
                    className="flex w-full items-center gap-2 rounded-lg px-2.5 py-2 text-xs text-slate-600 hover:bg-gray-50 hover:text-emerald-600"
                  >
                    <User className="h-3.5 w-3.5" />
                    <span>{lang === 'hi' ? 'खाता बदलें' : 'Switch Account'}</span>
                  </button>
                </div>
              </div>
            )}
          </div>

        </div>

      </div>
    </header>
  );
};