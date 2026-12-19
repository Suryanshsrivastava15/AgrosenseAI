import React, { useRef, useState } from 'react';
import { 
  UploadCloud, 
  Camera, 
  Apple, 
  Carrot, 
  Wheat, 
  Leaf, 
  HelpCircle, 
  ArrowRight, 
  ChevronRight, 
  Calendar, 
  TrendingUp, 
  ShieldCheck, 
  Cpu, 
  Sprout, 
  CheckCircle2, 
  AlertTriangle,
  FolderOpen,
  Image as ImageIcon
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { popularCrops, recentDetections } from '../data/agriData';

export const HomeView = ({ onNavigate, onUploadImage, onStartCamera }) => {
  const { lang, t } = useLanguage();
  const fileInputRef = useRef(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      onUploadImage(file);
      e.target.value = '';
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      onUploadImage(e.dataTransfer.files[0]);
    }
  };

  return (
    <div className="space-y-6 pb-12">
      
      {/* 1. TOP HERO BANNER (Case 1: Forest & Mint Light Theme) */}
      <div className="relative overflow-hidden rounded-3xl border border-emerald-200 bg-gradient-to-r from-emerald-50 via-white to-emerald-51/30 p-6 sm:p-8 lg:p-10 shadow-xl">
        {/* Background Harvest Crops Panorama */}
        <div 
          className="pointer-events-none absolute right-0 top-0 bottom-0 w-full lg:w-3/5 bg-cover bg-right opacity-15 mix-blend-multiply"
          style={{
            backgroundImage: `url('https://images.unsplash.com/photo-1610832958506-aa56368176cf?auto=format&fit=crop&w=1200&q=80')`
          }}
        />

        <div className="relative z-10 flex flex-col lg:flex-row items-start lg:items-center justify-between gap-8">
          {/* Left Text & CTAs */}
          <div className="max-w-xl space-y-4">
            <h1 className="font-heading text-2xl sm:text-3xl lg:text-4xl font-black tracking-tight text-slate-900 leading-tight">
              {lang === 'hi' ? (
                <>स्वस्थ फसलों, फलों और सब्जियों के लिए <span className="text-emerald-600">एआई</span></>
              ) : (
                <>AI for Healthier <br /><span className="text-slate-900">Crops, </span><span className="text-emerald-600">Fruits</span> and <span className="text-emerald-600">Vegetables</span></>
              )}
            </h1>
            <p className="text-xs sm:text-sm text-slate-600">
              {lang === 'hi' ? 'रोगों को समय से पहले पहचानें। सही जानकारी पाएं। बेहतर पैदावार लें।' : 'Detect diseases early. Get informed. Grow better.'}
            </p>

            <div className="flex items-center gap-3 pt-2">
              <button
                onClick={() => onNavigate('detection')}
                className="flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-emerald-700 transition-all active:scale-95"
              >
                <span>{lang === 'hi' ? 'रोग जांचें' : 'Detect Now'}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>
              <button
                onClick={() => onNavigate('guides')}
                className="rounded-xl border border-gray-300 bg-white px-5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-gray-50 hover:text-slate-900 transition-all shadow-sm"
              >
                {lang === 'hi' ? 'और जानें' : 'Learn More'}
              </button>
            </div>
          </div>

          {/* Right Script Text & 3-Feature Card */}
          <div className="flex flex-col sm:flex-row lg:flex-col items-end gap-4">
            <div className="hidden lg:block text-right pr-4 font-serif italic text-emerald-700 text-sm tracking-wide">
              Healthy Plants Happier People 🍃
            </div>

            <div className="rounded-2xl border border-emerald-100 bg-white/90 p-4 backdrop-blur-xl shadow-md space-y-3 w-full sm:w-72">
              <div className="flex items-center gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-50 text-emerald-600 border border-emerald-200">
                  <Sprout className="h-4 w-4" />
                </div>
                <div>
                  <h4 className="text-xs font-bold text-slate-900 leading-none">Multiple Crops</h4>
                  <p className="text-[10px] text-slate-500 mt-0.5">One Smart Solution</p>
                </div>
              </div>

              <div className="flex items-center gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-50 text-emerald-600 border border-emerald-200">
                  <Cpu className="h-4 w-4" />
                </div>
                <div>
                  <h4 className="text-xs font-bold text-slate-900 leading-none">AI-Powered Detection</h4>
                  <p className="text-[10px] text-slate-500 mt-0.5">Fast & Accurate</p>
                </div>
              </div>

              <div className="flex items-center gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-50 text-emerald-600 border border-emerald-200">
                  <ShieldCheck className="h-4 w-4" />
                </div>
                <div>
                  <h4 className="text-xs font-bold text-slate-900 leading-none">Support for Farmers</h4>
                  <p className="text-[10px] text-slate-500 mt-0.5">Knowledge at Your Fingertips</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. DUAL UPLOAD SECTION & QUICK ACTIONS */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-6">
        
        {/* Upload an Image Box */}
        <div className="md:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm flex flex-col justify-between">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-800 mb-3">
            <UploadCloud className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'तस्वीर अपलोड करें' : 'Upload an Image'}</span>
          </div>

          <div
            onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current && fileInputRef.current.click()}
            className={`flex flex-col items-center justify-center rounded-2xl border-2 border-dashed p-6 text-center cursor-pointer transition-all ${
              isDragging ? 'border-emerald-500 bg-emerald-50' : 'border-gray-200 bg-gray-50/50 hover:border-gray-300'
            }`}
          >
            <input
              ref={fileInputRef}
              type="file"
              accept="image/*"
              className="hidden"
              onChange={handleFileChange}
            />
            <div className="mb-2 flex h-10 w-10 items-center justify-center rounded-xl bg-gray-100 text-slate-500">
              <ImageIcon className="h-5 w-5" />
            </div>
            <p className="text-xs font-semibold text-slate-800">
              {lang === 'hi' ? 'तस्वीर यहां खींचें या चुनें' : 'Drag & drop an image here'}
            </p>
            <p className="text-[10px] text-slate-400 mt-1">
              Supports JPG, PNG, JPEG (Max 10MB)
            </p>

            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                fileInputRef.current && fileInputRef.current.click();
              }}
              className="mt-4 flex items-center gap-2 rounded-xl bg-emerald-600 px-4 py-2 text-xs font-bold text-white shadow-sm hover:bg-emerald-700 transition-all cursor-pointer active:scale-95"
            >
              <FolderOpen className="h-3.5 w-3.5" />
              <span>{lang === 'hi' ? 'फ़ाइल चुनें' : 'Choose File'}</span>
            </button>
          </div>
        </div>

        {/* Use Camera Box */}
        <div className="md:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm flex flex-col justify-between">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-800 mb-3">
            <Camera className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'कैमरा का उपयोग करें' : 'Use Camera'}</span>
          </div>

          <div
            onClick={onStartCamera}
            className="relative flex flex-col items-center justify-center rounded-2xl border border-gray-200 bg-gray-50 p-6 text-center cursor-pointer group hover:border-emerald-400 transition-all h-[180px] overflow-hidden"
          >
            {/* Background leaf specimen preview */}
            <div 
              className="absolute inset-0 bg-cover bg-center opacity-20 group-hover:scale-105 transition-transform"
              style={{
                backgroundImage: `url('https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=600&q=80')`
              }}
            />
            {/* Target Reticle Frame */}
            <div className="absolute inset-4 border border-dashed border-emerald-500/40 rounded-xl" />

            <div className="relative z-10 flex flex-col items-center gap-2">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-emerald-100 text-emerald-600 border border-emerald-200 shadow-sm group-hover:scale-110 transition-transform">
                <Camera className="h-5 w-5" />
              </div>
              <span className="text-xs font-bold text-slate-800 group-hover:text-emerald-700">
                {lang === 'hi' ? 'कैमरा शुरू करने के लिए क्लिक करें' : 'Click to start camera'}
              </span>
            </div>
          </div>
        </div>

        {/* Quick Actions Box */}
        <div className="md:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm flex flex-col justify-between">
          <div>
            <div className="text-xs font-bold text-slate-800 mb-3">
              {lang === 'hi' ? 'त्वरित विकल्प' : 'Quick Actions'}
            </div>

            <div className="grid grid-cols-2 gap-2.5">
              <button
                onClick={() => onNavigate('fruits')}
                className="flex items-center gap-2.5 rounded-xl border border-gray-200 bg-gray-50/60 p-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 hover:bg-emerald-50/30 transition-all"
              >
                <Apple className="h-4 w-4 text-red-500" />
                <span>{lang === 'hi' ? 'फल' : 'Fruits'}</span>
              </button>

              <button
                onClick={() => onNavigate('vegetables')}
                className="flex items-center gap-2.5 rounded-xl border border-gray-200 bg-gray-50/60 p-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 hover:bg-emerald-50/30 transition-all"
              >
                <Carrot className="h-4 w-4 text-orange-500" />
                <span>{lang === 'hi' ? 'सब्जियां' : 'Vegetables'}</span>
              </button>

              <button
                onClick={() => onNavigate('crops')}
                className="flex items-center gap-2.5 rounded-xl border border-gray-200 bg-gray-50/60 p-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 hover:bg-emerald-50/30 transition-all"
              >
                <Wheat className="h-4 w-4 text-amber-500" />
                <span>{lang === 'hi' ? 'फसलें' : 'Crops'}</span>
              </button>

              <button
                onClick={() => onNavigate('leaves')}
                className="flex items-center gap-2.5 rounded-xl border border-gray-200 bg-gray-50/60 p-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 hover:bg-emerald-50/30 transition-all"
              >
                <Leaf className="h-4 w-4 text-emerald-600" />
                <span>{lang === 'hi' ? 'पत्तियां' : 'Leaves'}</span>
              </button>
            </div>
          </div>

          {/* Not Sure Guide Card */}
          <div 
            onClick={() => onNavigate('guides')}
            className="mt-3 flex items-center justify-between rounded-xl border border-gray-200 bg-gray-50 p-3 hover:border-emerald-300 cursor-pointer transition-colors"
          >
            <div className="flex items-center gap-2.5">
              <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-emerald-100 text-emerald-600">
                <HelpCircle className="h-4 w-4" />
              </div>
              <div className="text-[11px]">
                <span className="font-bold text-slate-800 block">Not sure?</span>
                <span className="text-slate-500">Check our guide to identify common plant diseases.</span>
              </div>
            </div>
            <ArrowRight className="h-4 w-4 text-emerald-600" />
          </div>
        </div>

      </div>

      {/* 3. POPULAR CROPS ROW */}
      <div className="rounded-3xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-800">
            <Sprout className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'लोकप्रिय फसलें' : 'Popular Crops'}</span>
          </div>
          <button
            onClick={() => onNavigate('crops')}
            className="flex items-center gap-1 text-xs font-semibold text-emerald-600 hover:text-emerald-700"
          >
            <span>{lang === 'hi' ? 'सभी देखें' : 'View All'}</span>
            <ChevronRight className="h-3.5 w-3.5" />
          </button>
        </div>

        <div className="grid grid-cols-5 sm:grid-cols-10 gap-3">
          {popularCrops.map((crop) => (
            <button
              key={crop.id}
              onClick={() => onNavigate('crops')}
              className="group flex flex-col items-center gap-2 rounded-2xl border border-gray-200 bg-gray-50/50 p-2.5 transition-all hover:border-emerald-300 hover:bg-emerald-50/20"
            >
              <img
                src={crop.image}
                alt={crop.name}
                className="h-12 w-12 rounded-xl object-cover border border-gray-200 transition-transform group-hover:scale-105"
              />
              <span className="text-[11px] font-semibold text-slate-700 group-hover:text-slate-900 truncate w-full text-center">
                {lang === 'hi' ? crop.nameHi : crop.name}
              </span>
            </button>
          ))}
        </div>
      </div>

      {/* 4. OVERVIEW ROW WITH SPARKLINES */}
      <div className="rounded-3xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between mb-5">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-800">
            <TrendingUp className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'सिस्टम सांख्यिकी' : 'Overview'}</span>
          </div>
          <div className="flex items-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 px-3 py-1.5 text-xs text-slate-600 font-medium">
            <Calendar className="h-3.5 w-3.5" />
            <span>Last 7 Days</span>
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          
          {/* Card 1: Total Scans */}
          <div className="rounded-2xl border border-gray-200 bg-gray-50/60 p-4 flex items-center justify-between">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-emerald-100 text-emerald-600">
                  <Sprout className="h-4 w-4" />
                </div>
                <span className="text-xs text-slate-500">Total Scans</span>
              </div>
              <div className="font-heading text-xl font-bold text-slate-900">1,268</div>
              <span className="text-[11px] font-semibold text-emerald-600 flex items-center gap-0.5">
                ↑ 12%
              </span>
            </div>
            <svg className="h-10 w-24 text-emerald-600 stroke-current fill-none stroke-2" viewBox="0 0 100 30">
              <path d="M0,25 Q25,5 50,18 T100,5" />
            </svg>
          </div>

          {/* Card 2: Healthy Samples */}
          <div className="rounded-2xl border border-gray-200 bg-gray-50/60 p-4 flex items-center justify-between">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-emerald-100 text-emerald-600">
                  <ShieldCheck className="h-4 w-4" />
                </div>
                <span className="text-xs text-slate-500">Healthy Samples</span>
              </div>
              <div className="font-heading text-xl font-bold text-slate-900">892</div>
              <span className="text-[11px] font-semibold text-emerald-600 flex items-center gap-0.5">
                ↑ 8%
              </span>
            </div>
            <svg className="h-10 w-24 text-emerald-600 stroke-current fill-none stroke-2" viewBox="0 0 100 30">
              <path d="M0,20 Q30,10 60,15 T100,4" />
            </svg>
          </div>

          {/* Card 3: Diseased Samples */}
          <div className="rounded-2xl border border-gray-200 bg-gray-50/60 p-4 flex items-center justify-between">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-rose-100 text-rose-600">
                  <AlertTriangle className="h-4 w-4" />
                </div>
                <span className="text-xs text-slate-500">Diseased Samples</span>
              </div>
              <div className="font-heading text-xl font-bold text-slate-900">376</div>
              <span className="text-[11px] font-semibold text-rose-600 flex items-center gap-0.5">
                ↓ 4%
              </span>
            </div>
            <svg className="h-10 w-24 text-rose-600 stroke-current fill-none stroke-2" viewBox="0 0 100 30">
              <path d="M0,10 Q25,25 50,15 T100,28" />
            </svg>
          </div>

          {/* Card 4: Crops Supported */}
          <div className="rounded-2xl border border-gray-200 bg-gray-50/60 p-4 flex items-center justify-between">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-blue-100 text-blue-600">
                  <Wheat className="h-4 w-4" />
                </div>
                <span className="text-xs text-slate-500">Crops Supported</span>
              </div>
              <div className="font-heading text-xl font-bold text-slate-900">25+</div>
              <span className="text-[11px] font-semibold text-blue-600 flex items-center gap-0.5">
                ↑ 3%
              </span>
            </div>
            <svg className="h-10 w-24 text-blue-600 stroke-current fill-none stroke-2" viewBox="0 0 100 30">
              <path d="M0,25 Q35,5 70,20 T100,6" />
            </svg>
          </div>

        </div>
      </div>

      {/* 5. RECENT DETECTIONS ROW */}
      <div className="rounded-3xl border border-gray-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-800">
            <CheckCircle2 className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'हालिया निदान' : 'Recent Detections'}</span>
          </div>
          <button
            onClick={() => onNavigate('detection')}
            className="flex items-center gap-1 text-xs font-semibold text-emerald-600 hover:text-emerald-700"
          >
            <span>{lang === 'hi' ? 'सभी देखें' : 'View All'}</span>
            <ChevronRight className="h-3.5 w-3.5" />
          </button>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3.5">
          {recentDetections.map((item) => (
            <div
              key={item.id}
              onClick={() => onNavigate('detection')}
              className="flex items-center gap-3 rounded-2xl border border-gray-200 bg-gray-50/50 p-3 hover:border-emerald-300 hover:bg-emerald-50/20 cursor-pointer transition-all"
            >
              <img
                src={item.image}
                alt={item.title}
                className="h-12 w-12 rounded-xl object-cover border border-gray-200 shrink-0"
              />
              <div className="overflow-hidden">
                <h4 className="text-xs font-bold text-slate-900 truncate">
                  {lang === 'hi' ? item.titleHi : item.title}
                </h4>
                <span className="inline-block rounded bg-rose-100 text-rose-700 px-1.5 py-0.2 text-[9px] font-semibold mt-0.5">
                  {lang === 'hi' ? item.diseaseHi : item.disease}
                </span>
                <div className="text-[10px] text-slate-500 mt-1 font-mono">
                  Conf: {item.confidence}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

    </div>
  );
};