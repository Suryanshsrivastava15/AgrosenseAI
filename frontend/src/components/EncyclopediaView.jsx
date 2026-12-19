import React, { useState, useMemo } from 'react';
import { 
  Search, 
  Filter, 
  Sparkles, 
  ShieldCheck, 
  ShieldAlert, 
  AlertTriangle, 
  CheckCircle2, 
  Info, 
  X, 
  Calendar, 
  Thermometer, 
  Droplets, 
  ArrowUpRight,
  Apple,
  Carrot,
  Wheat,
  Leaf
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { plantCatalog } from '../data/plantData';

export const EncyclopediaView = ({ initialCategory = 'all', onSelectPlantForScan, onOpenRagWithQuery }) => {
  const { lang, t } = useLanguage();

  const [selectedCategory, setSelectedCategory] = useState(initialCategory); // 'all' | 'fruits' | 'vegetables' | 'crops' | 'leaves'
  const [filterTab, setFilterTab] = useState('all'); // 'all' | 'healthy' | 'diseased' | 'high_risk'
  const [searchQuery, setSearchQuery] = useState('');
  const [activeModalItem, setActiveModalItem] = useState(null);

  // Update if parent passes a specific category from sidebar
  React.useEffect(() => {
    if (initialCategory) {
      setSelectedCategory(initialCategory);
    }
  }, [initialCategory]);

  // Categories config
  const categories = [
    { id: 'all', label: lang === 'hi' ? 'सभी श्रेणियां' : 'All Categories', icon: Filter },
    { id: 'fruits', label: lang === 'hi' ? 'फल' : 'Fruits', icon: Apple },
    { id: 'vegetables', label: lang === 'hi' ? 'सब्जियां' : 'Vegetables', icon: Carrot },
    { id: 'crops', label: lang === 'hi' ? 'फसलें' : 'Crops', icon: Wheat },
    { id: 'leaves', label: lang === 'hi' ? 'पत्तियां' : 'Leaf Foliage', icon: Leaf },
  ];

  // Filtering logic
  const filteredPlants = useMemo(() => {
    return plantCatalog.filter((item) => {
      // Category filter
      if (selectedCategory !== 'all' && item.category !== selectedCategory) {
        return false;
      }

      // Tab status filter
      if (filterTab === 'healthy' && item.status !== 'healthy') {
        return false;
      }
      if (filterTab === 'diseased' && item.status !== 'diseased') {
        return false;
      }
      if (filterTab === 'high_risk' && (item.severity !== 'severe' && item.severity !== 'critical')) {
        return false;
      }

      // Search query filter
      if (searchQuery.trim() !== '') {
        const q = searchQuery.toLowerCase();
        const matchesName = item.name.toLowerCase().includes(q) || (item.hindiName && item.hindiName.includes(q));
        const matchesDisease = item.diseaseName && item.diseaseName.toLowerCase().includes(q);
        const matchesPathogen = item.pathogen && item.pathogen.toLowerCase().includes(q);
        return matchesName || matchesDisease || matchesPathogen;
      }

      return true;
    });
  }, [selectedCategory, filterTab, searchQuery]);

  // Severity badge style helper
  const getRiskBadge = (severity, status) => {
    if (status === 'healthy') {
      return {
        bg: 'bg-emerald-100 text-emerald-800 border-emerald-200',
        icon: CheckCircle2,
        label: lang === 'hi' ? 'स्वस्थ' : 'Safe / Healthy'
      };
    }
    switch (severity) {
      case 'critical':
        return {
          bg: 'bg-rose-100 text-rose-700 border-rose-200',
          icon: ShieldAlert,
          label: lang === 'hi' ? 'अति-गंभीर' : 'Critical Outbreak'
        };
      case 'severe':
        return {
          bg: 'bg-amber-100 text-amber-800 border-amber-200',
          icon: AlertTriangle,
          label: lang === 'hi' ? 'उच्च जोखिम' : 'High Risk'
        };
      case 'moderate':
      default:
        return {
          bg: 'bg-blue-100 text-blue-800 border-blue-200',
          icon: Info,
          label: lang === 'hi' ? 'सतर्कता' : 'Caution'
        };
    }
  };

  return (
    <div className="space-y-6 pb-12">
      
      {/* Header Banner */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-gray-200 pb-5">
        <div>
          <h1 className="font-heading text-2xl sm:text-3xl font-black tracking-tight text-slate-900 flex items-center gap-2.5">
            <span>{t('encyclopediaTitle')}</span>
          </h1>
          <p className="mt-1 text-xs sm:text-sm text-slate-600">
            {lang === 'hi' 
              ? 'फलों, सब्जियों व फसलों के रोगाणुओं, लक्षणों और उपचार का संपूर्ण विश्वकोश।' 
              : 'Botanical repository of foliar pathogens, symptoms, and spray regimes.'}
          </p>
        </div>

        {/* Search Bar */}
        <div className="relative w-full md:w-80">
          <Search className="pointer-events-none absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder={t('filterSearch')}
            className="w-full rounded-xl border border-gray-200 bg-gray-50/80 py-2.5 pl-10 pr-4 text-xs text-slate-900 placeholder-slate-400 transition-all focus:border-emerald-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-emerald-500/20 shadow-sm"
          />
        </div>
      </div>

      {/* Control Bar: Categories & Filter Tabs */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        
        {/* Category Pills */}
        <div className="flex flex-wrap gap-2">
          {categories.map((cat) => {
            const Icon = cat.icon;
            const isCatActive = selectedCategory === cat.id;
            return (
              <button
                key={cat.id}
                onClick={() => setSelectedCategory(cat.id)}
                className={`flex items-center gap-2 rounded-xl px-3.5 py-2 text-xs font-bold transition-all ${
                  isCatActive
                    ? 'bg-emerald-600 text-white shadow-sm'
                    : 'border border-gray-200 bg-white text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
                }`}
              >
                <Icon className="h-3.5 w-3.5" />
                <span>{cat.label}</span>
              </button>
            );
          })}
        </div>

        {/* Filter Tabs */}
        <div className="flex rounded-xl border border-gray-200 bg-white p-1 shadow-sm">
          <button
            onClick={() => setFilterTab('all')}
            className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
              filterTab === 'all'
                ? 'bg-gray-100 text-emerald-700 font-bold'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            {t('tabAll')}
          </button>
          <button
            onClick={() => setFilterTab('healthy')}
            className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
              filterTab === 'healthy'
                ? 'bg-gray-100 text-emerald-700 font-bold'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            {t('tabHealthy')}
          </button>
          <button
            onClick={() => setFilterTab('diseased')}
            className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
              filterTab === 'diseased'
                ? 'bg-gray-100 text-emerald-700 font-bold'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            {t('tabDiseased')}
          </button>
          <button
            onClick={() => setFilterTab('high_risk')}
            className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
              filterTab === 'high_risk'
                ? 'bg-gray-100 text-rose-700 font-bold'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            {t('tabHighRisk')}
          </button>
        </div>

      </div>

      {/* Grid-Based Specimen Cards */}
      {filteredPlants.length === 0 ? (
        <div className="rounded-3xl border border-gray-200 bg-white p-12 text-center shadow-sm">
          <Info className="mx-auto mb-3 h-8 w-8 text-slate-400" />
          <h3 className="font-heading text-base font-bold text-slate-800">
            {lang === 'hi' ? 'कोई परिणाम नहीं मिला' : 'No specimens match your search criteria'}
          </h3>
          <p className="mt-1 text-xs text-slate-500">
            {lang === 'hi' ? 'अन्य फ़िल्टर या खोज शब्द आज़माएं।' : 'Try resetting filters or searching with alternate keywords.'}
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {filteredPlants.map((item) => {
            const risk = getRiskBadge(item.severity, item.status);
            const RiskIcon = risk.icon;

            return (
              <div
                key={item.id}
                className="group relative flex flex-col overflow-hidden rounded-2xl border border-gray-200 bg-white transition-all duration-300 hover:border-emerald-300 hover:shadow-md hover:-translate-y-1 shadow-sm"
              >
                {/* Thumbnail Card with HD Image */}
                <div className="relative aspect-[4/3] w-full overflow-hidden bg-gray-100">
                  <img
                    src={item.imageUrl}
                    alt={item.name}
                    className="h-full w-full object-cover transition-transform duration-500 group-hover:scale-105"
                  />
                  
                  {/* Category Pill Tag */}
                  <span className="absolute top-3 left-3 rounded-md bg-white/90 px-2.5 py-1 text-[10px] font-mono uppercase font-bold text-slate-700 backdrop-blur-md border border-gray-200 shadow-sm">
                    {item.category}
                  </span>

                  {/* Risk Level Badge */}
                  <span className={`absolute top-3 right-3 flex items-center gap-1 rounded-full border px-2.5 py-0.5 text-[10px] font-bold uppercase backdrop-blur-md shadow-sm ${risk.bg}`}>
                    <RiskIcon className="h-3 w-3" />
                    <span>{risk.label}</span>
                  </span>
                </div>

                {/* Card Info Body */}
                <div className="flex flex-1 flex-col justify-between p-5 space-y-4">
                  <div>
                    <h3 className="font-heading text-base font-bold text-slate-900 group-hover:text-emerald-700 transition-colors">
                      {lang === 'hi' ? item.hindiName : item.name}
                    </h3>
                    
                    <div className="mt-1 flex items-center justify-between">
                      <span className="text-xs font-semibold text-emerald-600">
                        {lang === 'hi' ? (item.diseaseNameHi || 'स्वस्थ') : (item.diseaseName || 'Healthy')}
                      </span>
                    </div>

                    <p className="mt-0.5 text-[11px] italic font-mono text-slate-500 truncate">
                      {item.pathogen}
                    </p>

                    {/* Symptom snippet preview */}
                    <div className="mt-3 text-xs text-slate-600 line-clamp-2 leading-relaxed">
                      {(lang === 'hi' && item.symptomsHi ? item.symptomsHi[0] : item.symptoms[0])}
                    </div>
                  </div>

                  {/* Action: View Details */}
                  <button
                    onClick={() => setActiveModalItem(item)}
                    className="flex w-full items-center justify-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 py-2 text-xs font-semibold text-slate-700 transition-all hover:border-emerald-300 hover:bg-emerald-50 hover:text-emerald-700"
                  >
                    <span>{t('viewDetails')}</span>
                    <ArrowUpRight className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* VIEW DETAILS COMPREHENSIVE DOSSIER MODAL */}
      {activeModalItem && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-6 overflow-y-auto">
          {/* Backdrop */}
          <div
            onClick={() => setActiveModalItem(null)}
            className="fixed inset-0 bg-slate-900/60 backdrop-blur-sm"
          />

          {/* Modal Box */}
          <div className="relative w-full max-w-2xl overflow-hidden rounded-3xl border border-gray-200 bg-white p-6 sm:p-8 shadow-xl backdrop-blur-2xl z-10 max-h-[90vh] overflow-y-auto">
            
            {/* Close Button */}
            <button
              onClick={() => setActiveModalItem(null)}
              className="absolute right-4 top-4 rounded-xl p-2 text-slate-400 hover:bg-gray-100 hover:text-slate-700"
            >
              <X className="h-5 w-5" />
            </button>

            {/* Modal Header */}
            <div className="flex items-start gap-4 mb-6">
              <img
                src={activeModalItem.imageUrl}
                alt={activeModalItem.name}
                className="h-20 w-20 rounded-2xl object-cover border border-gray-200 shrink-0"
              />
              <div>
                <span className="rounded-full bg-emerald-100 px-2.5 py-0.5 text-[10px] font-bold uppercase tracking-wider text-emerald-800">
                  {activeModalItem.category.toUpperCase()} CATALOG ENTRY
                </span>
                <h2 className="font-heading text-xl sm:text-2xl font-black text-slate-900 mt-1">
                  {lang === 'hi' ? activeModalItem.hindiName : activeModalItem.name}
                </h2>
                <div className="flex flex-wrap items-center gap-2 mt-1">
                  <span className="text-xs font-semibold text-emerald-600">
                    {lang === 'hi' ? (activeModalItem.diseaseNameHi || 'स्वस्थ') : (activeModalItem.diseaseName || 'Healthy')}
                  </span>
                  <span className="text-slate-300">•</span>
                  <span className="text-xs italic font-mono text-slate-500">
                    {activeModalItem.pathogen}
                  </span>
                </div>
              </div>
            </div>

            {/* Metadata Grid */}
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 mb-6">
              <div className="rounded-xl border border-gray-200 bg-gray-50 p-3">
                <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                  <Thermometer className="h-3 w-3 text-emerald-600" />
                  Optimal Temp
                </span>
                <p className="mt-1 text-xs font-semibold text-slate-900">
                  {activeModalItem.optimalTemp}
                </p>
              </div>

              <div className="rounded-xl border border-gray-200 bg-gray-50 p-3">
                <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                  <Droplets className="h-3 w-3 text-blue-600" />
                  Humidity Trigger
                </span>
                <p className="mt-1 text-xs font-semibold text-slate-900">
                  {activeModalItem.humidityTrigger}
                </p>
              </div>

              <div className="rounded-xl border border-gray-200 bg-gray-50 p-3 col-span-2 sm:col-span-1">
                <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                  <ShieldAlert className="h-3 w-3 text-amber-600" />
                  Pathogen Class
                </span>
                <p className="mt-1 text-xs font-semibold text-slate-900">
                  {activeModalItem.pathogenType}
                </p>
              </div>
            </div>

            {/* Symptoms Section */}
            <div className="space-y-4 border-t border-gray-100 pt-5">
              <div>
                <h4 className="text-xs font-bold uppercase tracking-wider text-emerald-700 mb-2">
                  {t('symptoms')}
                </h4>
                <ul className="list-disc list-inside space-y-1.5 text-xs text-slate-600">
                  {(lang === 'hi' && activeModalItem.symptomsHi ? activeModalItem.symptomsHi : activeModalItem.symptoms).map((symptom, i) => (
                    <li key={i} className="leading-relaxed">{symptom}</li>
                  ))}
                </ul>
              </div>

              {/* Biological Cycle */}
              <div>
                <h4 className="text-xs font-bold uppercase tracking-wider text-cyan-700 mb-1.5">
                  {t('biologicalCycle')}
                </h4>
                <p className="text-xs text-slate-600 leading-relaxed bg-gray-50 p-3 rounded-xl border border-gray-200">
                  {lang === 'hi' && activeModalItem.biologicalCycleHi ? activeModalItem.biologicalCycleHi : activeModalItem.biologicalCycle}
                </p>
              </div>

              {/* Recommended Spray Regime */}
              <div>
                <h4 className="text-xs font-bold uppercase tracking-wider text-amber-700 mb-1.5">
                  {t('recommendedSpray')}
                </h4>
                <p className="text-xs text-slate-600 leading-relaxed bg-gray-50 p-3 rounded-xl border border-gray-200">
                  {lang === 'hi' && activeModalItem.recommendedSprayHi ? activeModalItem.recommendedSprayHi : activeModalItem.recommendedSpray}
                </p>
              </div>
            </div>

            {/* Bottom Actions */}
            <div className="mt-6 pt-5 border-t border-gray-100 flex flex-col sm:flex-row items-center justify-between gap-3">
              <button
                onClick={() => {
                  onOpenRagWithQuery(`How to prevent and cure ${activeModalItem.diseaseName || activeModalItem.name} in commercial farming?`);
                  setActiveModalItem(null);
                }}
                className="flex items-center gap-1.5 text-xs font-semibold text-emerald-700 hover:text-emerald-800"
              >
                <Sparkles className="h-4 w-4" />
                <span>{lang === 'hi' ? 'इस रोग पर RAG सलाहकार से पूछें' : 'Consult RAG AI regarding this pathogen'}</span>
              </button>

              <button
                onClick={() => setActiveModalItem(null)}
                className="w-full sm:w-auto rounded-xl bg-gray-100 px-4 py-2 text-xs font-bold text-slate-700 hover:bg-gray-200 hover:text-slate-900 transition-all"
              >
                {t('closeModal')}
              </button>
            </div>

          </div>
        </div>
      )}

    </div>
  );
};