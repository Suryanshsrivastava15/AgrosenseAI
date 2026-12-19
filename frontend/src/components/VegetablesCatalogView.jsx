import React, { useState } from 'react';
import { 
  ChevronRight, 
  ArrowRight, 
  CheckCircle2, 
  AlertTriangle, 
  Sprout, 
  ShieldCheck, 
  TrendingUp, 
  Users,
  X
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { vegetablesCatalog } from '../data/agriData';

export const VegetablesCatalogView = ({ onNavigate }) => {
  const { lang } = useLanguage();

  const [activeTab, setActiveTab] = useState('all');
  const [selectedVeg, setSelectedVeg] = useState(null);

  const filteredVeg = vegetablesCatalog.filter((item) => {
    if (activeTab === 'healthy') return !item.isWatchOut;
    if (activeTab === 'diseased') return item.isWatchOut;
    if (activeTab === 'high_yield') return item.type === 'high_yield';
    return true;
  });

  return (
    <div className="space-y-6 pb-12">
      
      {/* 1. BREADCRUMB & HEADER (Case 1: Forest & Mint Light Theme) */}
      <div className="relative overflow-hidden rounded-3xl border border-emerald-200 bg-gradient-to-r from-emerald-50 via-white to-emerald-50/30 p-6 sm:p-8 lg:p-10 shadow-xl">
        <div 
          className="pointer-events-none absolute right-0 top-0 bottom-0 w-full lg:w-2/5 bg-cover bg-right opacity-15 mix-blend-multiply"
          style={{
            backgroundImage: `url('https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80')`
          }}
        />

        <div className="relative z-10 max-w-xl space-y-3">
          <div className="flex items-center gap-2 text-xs font-semibold text-emerald-600">
            <span>Home</span>
            <ChevronRight className="h-3.5 w-3.5 text-slate-400" />
            <span className="text-slate-900 font-bold">Vegetables</span>
          </div>

          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-emerald-100 text-emerald-600 border border-emerald-200">
              <Sprout className="h-5 w-5" />
            </div>
            <h1 className="font-heading text-3xl sm:text-4xl font-black text-slate-900">
              {lang === 'hi' ? 'सब्जियां (Vegetables)' : 'Vegetables'}
            </h1>
          </div>
          <p className="text-xs sm:text-sm text-slate-600">
            {lang === 'hi'
              ? 'विभिन्न सब्जियों को जानें, रोगों का पता लगाएं और स्वस्थ पैदावार के लिए एआई अंतर्दृष्टि प्राप्त करें।'
              : 'Explore different vegetables, detect diseases, and get AI-powered insights for healthier harvests.'}
          </p>
        </div>

        <div className="hidden lg:block absolute top-6 right-10 text-right font-serif italic text-emerald-700 text-sm tracking-wide">
          Good Vegetables Brighter Tomorrows 🥕
        </div>
      </div>

      {/* 2. FILTER TABS & SORT DROPDOWN */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setActiveTab('all')}
            className={`rounded-xl px-4 py-2 text-xs font-bold transition-all ${
              activeTab === 'all'
                ? 'bg-emerald-600 text-white shadow-sm'
                : 'border border-gray-200 bg-white text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            {lang === 'hi' ? 'सभी सब्जियां' : 'All Vegetables'}
          </button>
          <button
            onClick={() => setActiveTab('healthy')}
            className={`rounded-xl px-4 py-2 text-xs font-bold transition-all ${
              activeTab === 'healthy'
                ? 'bg-emerald-600 text-white shadow-sm'
                : 'border border-gray-200 bg-white text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            {lang === 'hi' ? 'स्वस्थ' : 'Healthy'}
          </button>
          <button
            onClick={() => setActiveTab('diseased')}
            className={`rounded-xl px-4 py-2 text-xs font-bold transition-all ${
              activeTab === 'diseased'
                ? 'bg-emerald-600 text-white shadow-sm'
                : 'border border-gray-200 bg-white text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            {lang === 'hi' ? 'सामान्य रोग' : 'Common Diseases'}
          </button>
          <button
            onClick={() => setActiveTab('high_yield')}
            className={`rounded-xl px-4 py-2 text-xs font-bold transition-all ${
              activeTab === 'high_yield'
                ? 'bg-emerald-600 text-white shadow-sm'
                : 'border border-gray-200 bg-white text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            {lang === 'hi' ? 'अधिक पैदावार' : 'High Yield'}
          </button>
        </div>

        <div className="flex items-center gap-2 text-xs font-semibold text-slate-600 border border-gray-200 bg-white px-3.5 py-2 rounded-xl shadow-sm">
          <span>Sort by: Name (A - Z)</span>
        </div>
      </div>

      {/* 3. VEGETABLES GRID */}
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
        {filteredVeg.map((veg) => (
          <div
            key={veg.id}
            className="group flex flex-col justify-between overflow-hidden rounded-2xl border border-gray-200 bg-white p-3 shadow-sm transition-all hover:border-emerald-300 hover:shadow-md hover:-translate-y-1"
          >
            <div>
              <div className="relative aspect-[4/3] w-full overflow-hidden rounded-xl bg-gray-100">
                <img
                  src={veg.image}
                  alt={veg.name}
                  className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-105"
                />
                <span
                  className={`absolute top-2 left-2 flex items-center gap-1 rounded-md px-2 py-0.5 text-[10px] font-bold uppercase backdrop-blur-md ${
                    veg.isWatchOut
                      ? 'bg-amber-100 text-amber-800 border border-amber-200'
                      : 'bg-emerald-100 text-emerald-800 border border-emerald-200'
                  }`}
                >
                  {veg.isWatchOut ? <AlertTriangle className="h-2.5 w-2.5" /> : <CheckCircle2 className="h-2.5 w-2.5" />}
                  <span>{veg.status}</span>
                </span>
              </div>

              <div className="mt-3 space-y-1">
                <h3 className="font-heading text-sm font-bold text-slate-900 group-hover:text-emerald-700 transition-colors">
                  {lang === 'hi' ? veg.nameHi : veg.name}
                </h3>
                <p className="text-[11px] text-slate-500 line-clamp-2 leading-relaxed">
                  {lang === 'hi' ? veg.descHi : veg.desc}
                </p>
              </div>
            </div>

            <button
              onClick={() => setSelectedVeg(veg)}
              className="mt-4 flex w-full items-center justify-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 py-1.5 text-xs font-semibold text-slate-700 group-hover:border-emerald-300 group-hover:text-emerald-700 group-hover:bg-emerald-50/50 transition-all"
            >
              <span>View Details</span>
              <ArrowRight className="h-3 w-3" />
            </button>
          </div>
        ))}
      </div>

      {/* 4. BOTTOM BANNER */}
      <div className="flex flex-col lg:flex-row items-center justify-between gap-6 rounded-3xl border border-emerald-200 bg-emerald-50/40 p-6 shadow-sm">
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-6 text-xs text-slate-600">
          <div className="flex items-center gap-2.5">
            <Sprout className="h-5 w-5 text-emerald-600" />
            <div>
              <div className="font-bold text-slate-900">30+</div>
              <span className="text-[10px] text-slate-500">Vegetables Supported</span>
            </div>
          </div>
          <div className="flex items-center gap-2.5">
            <ShieldCheck className="h-5 w-5 text-emerald-600" />
            <div>
              <div className="font-bold text-slate-900">Accurate</div>
              <span className="text-[10px] text-slate-500">Disease Detection</span>
            </div>
          </div>
          <div className="flex items-center gap-2.5">
            <TrendingUp className="h-5 w-5 text-emerald-600" />
            <div>
              <div className="font-bold text-slate-900">Better Yield</div>
              <span className="text-[10px] text-slate-500">With AI Insights</span>
            </div>
          </div>
          <div className="flex items-center gap-2.5">
            <Users className="h-5 w-5 text-emerald-600" />
            <div>
              <div className="font-bold text-slate-900">Trusted</div>
              <span className="text-[10px] text-slate-500">By Farmers</span>
            </div>
          </div>
        </div>

        <button
          onClick={() => onNavigate('detection')}
          className="flex items-center gap-2 rounded-xl bg-emerald-600 border border-emerald-600 px-5 py-2.5 text-xs font-bold text-white hover:bg-emerald-700 transition-all shrink-0 shadow-sm"
        >
          <span>Explore All Vegetables</span>
          <ArrowRight className="h-3.5 w-3.5" />
        </button>
      </div>

      {/* Modal */}
      {selectedVeg && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <div onClick={() => setSelectedVeg(null)} className="fixed inset-0 bg-slate-900/50 backdrop-blur-sm" />
          <div className="relative w-full max-w-md rounded-3xl border border-gray-200 bg-white p-6 shadow-2xl z-10 space-y-4">
            <button onClick={() => setSelectedVeg(null)} className="absolute right-4 top-4 text-slate-400 hover:text-slate-700">
              <X className="h-5 w-5" />
            </button>
            <img src={selectedVeg.image} alt={selectedVeg.name} className="h-44 w-full rounded-2xl object-cover border border-gray-200" />
            <div>
              <span className={`inline-block rounded px-2 py-0.5 text-[10px] font-bold uppercase mb-1 ${selectedVeg.isWatchOut ? 'bg-amber-100 text-amber-800' : 'bg-emerald-100 text-emerald-800'}`}>
                {selectedVeg.status}
              </span>
              <h3 className="text-xl font-bold text-slate-900">{selectedVeg.name}</h3>
              <p className="text-xs text-slate-600 mt-2">{selectedVeg.desc}</p>
            </div>
            <button
              onClick={() => {
                setSelectedVeg(null);
                onNavigate('detection');
              }}
              className="w-full flex items-center justify-center gap-2 rounded-xl bg-emerald-600 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-emerald-700"
            >
              <span>Scan Vegetable for Diseases</span>
              <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        </div>
      )}

    </div>
  );
};