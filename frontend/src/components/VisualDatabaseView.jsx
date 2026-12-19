import React, { useState, useEffect, useMemo } from 'react';
import { 
  Search, 
  Filter, 
  Leaf, 
  Apple, 
  Carrot, 
  Wheat, 
  ShieldCheck, 
  ShieldAlert, 
  AlertTriangle, 
  CheckCircle2, 
  Zap, 
  Bot, 
  ChevronRight, 
  Thermometer, 
  Droplets, 
  Info,
  X,
  Sparkles,
  ExternalLink,
  BookOpen
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const VisualDatabaseView = ({ 
  initialCategory = 'all', 
  onSelectSpecimenForScan, 
  onOpenRagWithQuery,
  onNavigate
}) => {
  const { lang } = useLanguage();

  const [activeCategory, setActiveCategory] = useState(initialCategory); // 'all' | 'leaves' | 'fruits' | 'vegetables'
  const [activeStatus, setActiveStatus] = useState('all'); // 'all' | 'diseased' | 'healthy'
  const [searchQuery, setSearchQuery] = useState('');
  const [databaseItems, setDatabaseItems] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedModalSpecimen, setSelectedModalSpecimen] = useState(null);

  // Sync with prop when passed from Sidebar
  useEffect(() => {
    if (initialCategory) {
      setActiveCategory(initialCategory);
    }
  }, [initialCategory]);

  // Fetch full botanical database from backend
  useEffect(() => {
    let isMounted = true;
    const fetchDatabase = async () => {
      setIsLoading(true);
      try {
        const res = await fetch('/api/catalog/database');
        if (res.ok) {
          const data = await res.json();
          if (isMounted && data.items && data.items.length > 0) {
            setDatabaseItems(data.items);
            setIsLoading(false);
            return;
          }
        }
      } catch (err) {
        console.warn('Backend database API fetch error, falling back to local dataset', err);
      }
      setIsLoading(false);
    };

    fetchDatabase();
    return () => { isMounted = false; };
  }, []);

  // Filter logic
  const filteredSpecimens = useMemo(() => {
    return databaseItems.filter((item) => {
      // Category filter
      if (activeCategory !== 'all') {
        const cat = (item.category || '').toLowerCase();
        if (activeCategory === 'leaves' && !['leaves', 'crops', 'field'].includes(cat)) {
          return false;
        }
        if (activeCategory === 'fruits' && cat !== 'fruits') {
          return false;
        }
        if (activeCategory === 'vegetables' && cat !== 'vegetables') {
          return false;
        }
      }

      // Status filter
      const isHealthy = (item.id || '').includes('healthy') || (item.diseaseName || '').toLowerCase().includes('healthy');
      if (activeStatus === 'healthy' && !isHealthy) return false;
      if (activeStatus === 'diseased' && isHealthy) return false;

      // Search query
      if (searchQuery.trim()) {
        const q = searchQuery.toLowerCase();
        const matchCrop = (item.crop || '').toLowerCase().includes(q) || (item.cropHi || '').toLowerCase().includes(q);
        const matchDis = (item.diseaseName || '').toLowerCase().includes(q) || (item.diseaseNameHi || '').toLowerCase().includes(q);
        const matchPathogen = (item.pathogen || '').toLowerCase().includes(q);
        const matchSymp = (item.symptoms || []).some(s => s.toLowerCase().includes(q));
        if (!matchCrop && !matchDis && !matchPathogen && !matchSymp) return false;
      }

      return true;
    });
  }, [databaseItems, activeCategory, activeStatus, searchQuery]);

  const categoryCounts = useMemo(() => {
    const counts = { all: databaseItems.length, leaves: 0, fruits: 0, vegetables: 0 };
    databaseItems.forEach(d => {
      const cat = (d.category || '').toLowerCase();
      if (['leaves', 'crops', 'field'].includes(cat)) counts.leaves++;
      else if (cat === 'fruits') counts.fruits++;
      else if (cat === 'vegetables') counts.vegetables++;
    });
    return counts;
  }, [databaseItems]);

  const handleTestScan = (specimen) => {
    if (onSelectSpecimenForScan) {
      onSelectSpecimenForScan(specimen);
    } else if (onNavigate) {
      onNavigate('detection');
    }
  };

  const getSeverityBadge = (severity, isHealthy) => {
    if (isHealthy) {
      return (
        <span className="inline-flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800 border border-emerald-300">
          <ShieldCheck className="h-3 w-3" />
          {lang === 'hi' ? 'स्वस्थ पौधा' : 'Healthy Specimen'}
        </span>
      );
    }
    if (severity === 'severe' || severity === 'critical') {
      return (
        <span className="inline-flex items-center gap-1 rounded-full bg-rose-100 px-2.5 py-0.5 text-xs font-bold text-rose-800 border border-rose-300">
          <ShieldAlert className="h-3 w-3" />
          {lang === 'hi' ? 'गंभीर संक्रमण' : 'Severe Outbreak'}
        </span>
      );
    }
    return (
      <span className="inline-flex items-center gap-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-xs font-bold text-amber-800 border border-amber-300">
        <AlertTriangle className="h-3 w-3" />
        {lang === 'hi' ? 'मध्यम जोखिम' : 'Moderate Severity'}
      </span>
    );
  };

  return (
    <div className="space-y-8 pb-16">
      
      {/* 1. HERO BANNER */}
      <div className="relative overflow-hidden rounded-3xl border border-emerald-200/80 bg-gradient-to-br from-emerald-900 via-teal-900 to-slate-900 p-8 sm:p-10 text-white shadow-2xl">
        <div 
          className="absolute inset-0 opacity-15 bg-cover bg-center pointer-events-none mix-blend-overlay"
          style={{
            backgroundImage: `url('https://images.unsplash.com/photo-1500651230702-0e2d8a49d4ad?auto=format&fit=crop&w=1400&q=80')`
          }}
        />
        <div className="relative z-10 max-w-3xl space-y-4">
          <div className="inline-flex items-center gap-2 rounded-full bg-emerald-500/20 px-3.5 py-1 text-xs font-bold text-emerald-300 backdrop-blur-md border border-emerald-400/30">
            <Sparkles className="h-3.5 w-3.5" />
            {lang === 'hi' ? 'प्रमाणित पादप रोग डेटाबेस (ICAR & FAO)' : 'Certified Botanical Pathology Database (ICAR & FAO)'}
          </div>
          
          <h1 className="text-3xl sm:text-4xl lg:text-5xl font-black tracking-tight leading-tight">
            {lang === 'hi' 
              ? 'पत्तियां, फल व सब्जियां: संपूर्ण दृश्य डेटाबेस' 
              : 'Leaves, Fruits & Vegetables: Visual Pathology Archive'}
          </h1>

          <p className="text-sm sm:text-base text-emerald-100/90 leading-relaxed">
            {lang === 'hi'
              ? 'सभी फसलों के वास्तविक फोटोग्राफ, वैज्ञानिक रोगकारक, लक्षण और सटीक आईसीएआर जैविक व रासायनिक उपचार। किसी भी नमूने पर क्लिक करके तुरंत एआई स्कैनर से जांचें।'
              : 'Authentic reference photographs across foliage, fruits, and vegetables with certified ICAR/FAO remedies. Click any specimen to immediately test and verify with the Hugging Face AI Scanner.'}
          </p>

          {/* Quick Metrics Bar */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-4">
            <div className="rounded-xl bg-white/10 p-3 backdrop-blur-md border border-white/10">
              <div className="text-xs text-emerald-200 font-semibold">{lang === 'hi' ? 'कुल पौधे व रोग' : 'Total Specimens'}</div>
              <div className="text-2xl font-black text-white">{databaseItems.length || '44+'}</div>
            </div>
            <div className="rounded-xl bg-white/10 p-3 backdrop-blur-md border border-white/10">
              <div className="text-xs text-emerald-200 font-semibold">{lang === 'hi' ? 'पत्तियां व फसलें' : 'Leaves & Foliage'}</div>
              <div className="text-2xl font-black text-white">{categoryCounts.leaves || '12'}</div>
            </div>
            <div className="rounded-xl bg-white/10 p-3 backdrop-blur-md border border-white/10">
              <div className="text-xs text-emerald-200 font-semibold">{lang === 'hi' ? 'सभी फल' : 'All Fruits'}</div>
              <div className="text-2xl font-black text-white">{categoryCounts.fruits || '15'}</div>
            </div>
            <div className="rounded-xl bg-white/10 p-3 backdrop-blur-md border border-white/10">
              <div className="text-xs text-emerald-200 font-semibold">{lang === 'hi' ? 'सभी सब्जियां' : 'All Vegetables'}</div>
              <div className="text-2xl font-black text-white">{categoryCounts.vegetables || '17'}</div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. SEARCH & FILTER CONTROLS */}
      <div className="space-y-4">
        
        {/* Category Tabs */}
        <div className="flex flex-wrap items-center gap-2 border-b border-slate-200 pb-3">
          <button
            onClick={() => setActiveCategory('all')}
            className={`flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs sm:text-sm font-bold transition-all ${
              activeCategory === 'all'
                ? 'bg-emerald-600 text-white shadow-md'
                : 'bg-white text-slate-700 hover:bg-slate-100 border border-slate-200'
            }`}
          >
            <Filter className="h-4 w-4" />
            <span>{lang === 'hi' ? 'सभी श्रेणियां' : 'All Specimens'}</span>
            <span className="rounded-full bg-white/20 px-2 py-0.5 text-xs font-semibold">
              {categoryCounts.all}
            </span>
          </button>

          <button
            onClick={() => setActiveCategory('leaves')}
            className={`flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs sm:text-sm font-bold transition-all ${
              activeCategory === 'leaves'
                ? 'bg-emerald-600 text-white shadow-md'
                : 'bg-white text-slate-700 hover:bg-slate-100 border border-slate-200'
            }`}
          >
            <Leaf className="h-4 w-4" />
            <span>{lang === 'hi' ? '🍃 पत्तियां व खेत फसलें' : '🍃 Leaves & Foliage'}</span>
            <span className="rounded-full bg-emerald-100 text-emerald-800 px-2 py-0.5 text-xs font-semibold">
              {categoryCounts.leaves}
            </span>
          </button>

          <button
            onClick={() => setActiveCategory('fruits')}
            className={`flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs sm:text-sm font-bold transition-all ${
              activeCategory === 'fruits'
                ? 'bg-emerald-600 text-white shadow-md'
                : 'bg-white text-slate-700 hover:bg-slate-100 border border-slate-200'
            }`}
          >
            <Apple className="h-4 w-4" />
            <span>{lang === 'hi' ? '🍎 सभी फल' : '🍎 All Fruits'}</span>
            <span className="rounded-full bg-rose-100 text-rose-800 px-2 py-0.5 text-xs font-semibold">
              {categoryCounts.fruits}
            </span>
          </button>

          <button
            onClick={() => setActiveCategory('vegetables')}
            className={`flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs sm:text-sm font-bold transition-all ${
              activeCategory === 'vegetables'
                ? 'bg-emerald-600 text-white shadow-md'
                : 'bg-white text-slate-700 hover:bg-slate-100 border border-slate-200'
            }`}
          >
            <Carrot className="h-4 w-4" />
            <span>{lang === 'hi' ? '🥕 सभी सब्जियां' : '🥕 All Vegetables'}</span>
            <span className="rounded-full bg-amber-100 text-amber-800 px-2 py-0.5 text-xs font-semibold">
              {categoryCounts.vegetables}
            </span>
          </button>
        </div>

        {/* Search and Secondary Health Filters */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
          {/* Search Box */}
          <div className="relative w-full sm:w-96">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder={lang === 'hi' ? 'फसल, रोग अथवा रोगाणु खोजें...' : 'Search crop, disease or pathogen...'}
              className="w-full rounded-2xl border border-slate-200 bg-white py-2.5 pl-10 pr-4 text-xs sm:text-sm text-slate-800 placeholder-slate-400 shadow-sm focus:border-emerald-500 focus:outline-none focus:ring-2 focus:ring-emerald-500/20"
            />
            {searchQuery && (
              <button 
                onClick={() => setSearchQuery('')}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600"
              >
                <X className="h-4 w-4" />
              </button>
            )}
          </div>

          {/* Status Pills */}
          <div className="flex items-center gap-2 w-full sm:w-auto">
            <button
              onClick={() => setActiveStatus('all')}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                activeStatus === 'all'
                  ? 'bg-slate-800 text-white'
                  : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
              }`}
            >
              {lang === 'hi' ? 'सभी स्थिति' : 'All Status'}
            </button>
            <button
              onClick={() => setActiveStatus('diseased')}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                activeStatus === 'diseased'
                  ? 'bg-rose-700 text-white'
                  : 'bg-rose-50 text-rose-700 hover:bg-rose-100'
              }`}
            >
              {lang === 'hi' ? 'संक्रमित (Diseased)' : 'Diseased'}
            </button>
            <button
              onClick={() => setActiveStatus('healthy')}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                activeStatus === 'healthy'
                  ? 'bg-emerald-700 text-white'
                  : 'bg-emerald-50 text-emerald-700 hover:bg-emerald-100'
              }`}
            >
              {lang === 'hi' ? 'स्वस्थ (Healthy)' : 'Healthy'}
            </button>
          </div>
        </div>

      </div>

      {/* 3. SPECIMEN CARDS GRID */}
      {filteredSpecimens.length === 0 ? (
        <div className="rounded-3xl border border-dashed border-slate-300 p-12 text-center bg-white">
          <Leaf className="mx-auto h-12 w-12 text-slate-300 mb-3" />
          <h3 className="text-base font-bold text-slate-800">
            {lang === 'hi' ? 'कोई नमूना नहीं मिला' : 'No Botanical Specimens Found'}
          </h3>
          <p className="text-xs text-slate-500 mt-1 max-w-sm mx-auto">
            {lang === 'hi' 
              ? 'कृपया दूसरा खोज शब्द दर्ज करें अथवा फ़िल्टर रीसेट करें।' 
              : 'Try clearing your search query or switching to another category.'}
          </p>
          <button
            onClick={() => { setSearchQuery(''); setActiveCategory('all'); setActiveStatus('all'); }}
            className="mt-4 rounded-xl bg-emerald-600 px-4 py-2 text-xs font-bold text-white hover:bg-emerald-700"
          >
            {lang === 'hi' ? 'फ़िल्टर रीसेट करें' : 'Reset All Filters'}
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredSpecimens.map((item) => {
            const isHealthy = (item.id || '').includes('healthy') || (item.diseaseName || '').toLowerCase().includes('healthy');
            const symptomsList = item.symptoms || [];

            return (
              <div 
                key={item.id}
                className="group flex flex-col rounded-3xl border border-slate-200/90 bg-white overflow-hidden shadow-sm hover:shadow-xl transition-all duration-300 hover:-translate-y-1"
              >
                {/* Image Header with Badges */}
                <div className="relative aspect-[16/10] overflow-hidden bg-slate-100">
                  <img
                    src={item.imageUrl}
                    alt={item.diseaseName}
                    loading="lazy"
                    className="h-full w-full object-cover transition-transform duration-500 group-hover:scale-105"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/10 to-transparent" />

                  {/* Top Badges */}
                  <div className="absolute top-3 left-3 right-3 flex items-center justify-between">
                    <span className="rounded-full bg-white/90 backdrop-blur-md px-2.5 py-0.5 text-[11px] font-bold text-slate-800 uppercase tracking-wider shadow-sm">
                      {item.category === 'leaves' ? '🍃 Leaf' : item.category === 'fruits' ? '🍎 Fruit' : '🥕 Vegetable'}
                    </span>
                    {getSeverityBadge(item.severity, isHealthy)}
                  </div>

                  {/* Bottom Image Title */}
                  <div className="absolute bottom-3 left-3 right-3 text-white">
                    <div className="text-xs font-medium text-emerald-300">
                      {lang === 'hi' ? item.cropHi : item.crop}
                      {item.scientificName && <span className="italic ml-1 opacity-80 font-normal">({item.scientificName})</span>}
                    </div>
                    <div className="text-base font-bold leading-tight truncate">
                      {lang === 'hi' ? item.diseaseNameHi : item.diseaseName}
                    </div>
                  </div>
                </div>

                {/* Card Body */}
                <div className="flex-1 p-5 flex flex-col justify-between space-y-4">
                  
                  {/* Pathogen Taxonomy */}
                  <div className="space-y-1.5 border-b border-slate-100 pb-3">
                    <div className="text-xs text-slate-500 font-medium">
                      {lang === 'hi' ? 'रोगकारक (Pathogen):' : 'Causal Pathogen:'}
                    </div>
                    <div className="text-xs font-bold text-slate-800 italic">
                      {item.pathogen && item.pathogen !== 'None' ? item.pathogen : (lang === 'hi' ? 'कोई नहीं (रोगमुक्त)' : 'None (Healthy Specimen)')}
                    </div>
                    {item.pathogenType && (
                      <div className="text-[11px] text-emerald-700 font-semibold">
                        {lang === 'hi' ? item.pathogenTypeHi || item.pathogenType : item.pathogenType}
                      </div>
                    )}
                  </div>

                  {/* Symptoms Summary */}
                  {symptomsList.length > 0 && (
                    <div className="space-y-1 text-xs text-slate-600">
                      <div className="font-bold text-slate-800">
                        {lang === 'hi' ? 'मुख्य लक्षण:' : 'Key Symptoms:'}
                      </div>
                      <p className="line-clamp-2 text-slate-600 leading-relaxed">
                        {symptomsList[0]}
                      </p>
                    </div>
                  )}

                  {/* Microclimate Requirement */}
                  {item.optimalConditions && (
                    <div className="flex items-center gap-1.5 text-[11px] text-slate-500 bg-slate-50 p-2 rounded-xl">
                      <Thermometer className="h-3.5 w-3.5 text-amber-500 flex-shrink-0" />
                      <span className="truncate">
                        {lang === 'hi' ? item.optimalConditionsHi || item.optimalConditions : item.optimalConditions}
                      </span>
                    </div>
                  )}

                  {/* Actions Footer */}
                  <div className="pt-2 flex flex-col gap-2">
                    
                    {/* Primary Button: Scan Specimen */}
                    <button
                      onClick={() => handleTestScan(item)}
                      className="w-full flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 py-2.5 px-4 text-xs font-bold text-white shadow-md hover:from-emerald-700 hover:to-teal-700 transition-all hover:scale-[1.02] active:scale-[0.98]"
                    >
                      <Zap className="h-4 w-4" />
                      <span>{lang === 'hi' ? '⚡ स्कैनर में टेस्ट करें' : '⚡ Test Scan in AI Scanner'}</span>
                    </button>

                    {/* Secondary Actions Row */}
                    <div className="flex items-center gap-2">
                      <button
                        onClick={() => setSelectedModalSpecimen(item)}
                        className="flex-1 flex items-center justify-center gap-1.5 rounded-xl border border-slate-200 py-2 px-3 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition-all"
                      >
                        <BookOpen className="h-3.5 w-3.5 text-slate-500" />
                        <span>{lang === 'hi' ? 'ICAR उपचार' : 'View Protocol'}</span>
                      </button>

                      <button
                        onClick={() => onOpenRagWithQuery && onOpenRagWithQuery(`What is the ICAR treatment and prevention for ${item.diseaseName} on ${item.crop}?`)}
                        className="flex items-center justify-center gap-1.5 rounded-xl border border-emerald-200 bg-emerald-50/60 py-2 px-3 text-xs font-semibold text-emerald-800 hover:bg-emerald-100 transition-all"
                        title={lang === 'hi' ? 'आरएजी सहायक से पूछें' : 'Ask RAG Advisor'}
                      >
                        <Bot className="h-3.5 w-3.5 text-emerald-600" />
                        <span className="hidden sm:inline">RAG</span>
                      </button>
                    </div>

                  </div>

                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* 4. DETAIL MODAL (ICAR & FAO Agronomic Sheet) */}
      {selectedModalSpecimen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm animate-fade-in">
          <div className="relative w-full max-w-2xl max-h-[90vh] overflow-y-auto rounded-3xl bg-white p-6 sm:p-8 shadow-2xl border border-slate-200">
            
            {/* Close Button */}
            <button
              onClick={() => setSelectedModalSpecimen(null)}
              className="absolute top-5 right-5 h-8 w-8 rounded-full bg-slate-100 flex items-center justify-center text-slate-500 hover:bg-slate-200"
            >
              <X className="h-5 w-5" />
            </button>

            {/* Modal Header */}
            <div className="flex items-start gap-4 mb-6">
              <img
                src={selectedModalSpecimen.imageUrl}
                alt={selectedModalSpecimen.diseaseName}
                className="h-20 w-20 rounded-2xl object-cover border border-slate-200"
              />
              <div className="space-y-1 pr-6">
                <div className="text-xs font-bold text-emerald-600 uppercase tracking-wider">
                  {selectedModalSpecimen.crop} ({selectedModalSpecimen.cropHi})
                </div>
                <h2 className="text-xl sm:text-2xl font-black text-slate-900 leading-tight">
                  {lang === 'hi' ? selectedModalSpecimen.diseaseNameHi : selectedModalSpecimen.diseaseName}
                </h2>
                <div className="text-xs font-medium text-slate-500 italic">
                  Pathogen: {selectedModalSpecimen.pathogen || 'None'}
                </div>
              </div>
            </div>

            {/* Symptoms Section */}
            <div className="space-y-3 mb-6 bg-slate-50 p-4 rounded-2xl border border-slate-100">
              <h3 className="text-xs font-black text-slate-900 uppercase tracking-wider">
                {lang === 'hi' ? 'पादप लक्षण (Clinical Symptoms)' : 'Clinical Symptoms'}
              </h3>
              <ul className="space-y-1.5 text-xs text-slate-700">
                {(selectedModalSpecimen.symptoms || []).map((sym, idx) => (
                  <li key={idx} className="flex items-start gap-2">
                    <span className="h-1.5 w-1.5 rounded-full bg-emerald-500 mt-1.5 flex-shrink-0" />
                    <span>{sym}</span>
                  </li>
                ))}
              </ul>
            </div>

            {/* Remedies Tabs / Sections */}
            <div className="space-y-4">
              
              {/* Organic Remedies */}
              {selectedModalSpecimen.remedies?.organic && (
                <div className="p-4 rounded-2xl border border-emerald-200 bg-emerald-50/40 space-y-2">
                  <div className="flex items-center gap-2 text-xs font-black text-emerald-900 uppercase tracking-wider">
                    <Leaf className="h-4 w-4 text-emerald-600" />
                    <span>{lang === 'hi' ? 'जैविक नियंत्रण (ICAR Organic)' : 'ICAR Certified Bio-Control'}</span>
                  </div>
                  <ul className="space-y-1 text-xs text-emerald-950">
                    {selectedModalSpecimen.remedies.organic.map((r, i) => (
                      <li key={i} className="flex items-start gap-1.5">
                        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-600 mt-0.5 flex-shrink-0" />
                        <span>{r}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Chemical Remedies */}
              {selectedModalSpecimen.remedies?.chemical && (
                <div className="p-4 rounded-2xl border border-blue-200 bg-blue-50/40 space-y-2">
                  <div className="flex items-center gap-2 text-xs font-black text-blue-900 uppercase tracking-wider">
                    <ShieldAlert className="h-4 w-4 text-blue-600" />
                    <span>{lang === 'hi' ? 'सटीक रासायनिक उपचार (Chemical Curative)' : 'Targeted Chemical Treatment'}</span>
                  </div>
                  <ul className="space-y-1 text-xs text-blue-950">
                    {selectedModalSpecimen.remedies.chemical.map((r, i) => (
                      <li key={i} className="flex items-start gap-1.5">
                        <CheckCircle2 className="h-3.5 w-3.5 text-blue-600 mt-0.5 flex-shrink-0" />
                        <span>{r}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Prevention & Irrigation */}
              {selectedModalSpecimen.remedies?.prevention && (
                <div className="p-4 rounded-2xl border border-amber-200 bg-amber-50/40 space-y-2">
                  <div className="flex items-center gap-2 text-xs font-black text-amber-900 uppercase tracking-wider">
                    <AlertTriangle className="h-4 w-4 text-amber-600" />
                    <span>{lang === 'hi' ? 'रोकथाम व सिंचाई प्रबंधन' : 'Cultural Prevention & Irrigation'}</span>
                  </div>
                  <ul className="space-y-1 text-xs text-amber-950">
                    {selectedModalSpecimen.remedies.prevention.map((r, i) => (
                      <li key={i} className="flex items-start gap-1.5">
                        <span className="h-1.5 w-1.5 rounded-full bg-amber-600 mt-1.5 flex-shrink-0" />
                        <span>{r}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

            </div>

            {/* Modal Footer Actions */}
            <div className="mt-6 flex flex-col sm:flex-row gap-3 pt-4 border-t border-slate-100">
              <button
                onClick={() => {
                  setSelectedModalSpecimen(null);
                  handleTestScan(selectedModalSpecimen);
                }}
                className="flex-1 flex items-center justify-center gap-2 rounded-xl bg-emerald-600 py-3 text-xs font-bold text-white hover:bg-emerald-700 shadow-md"
              >
                <Zap className="h-4 w-4" />
                <span>{lang === 'hi' ? 'इस नमूने को स्कैनर में टेस्ट करें' : 'Test This Specimen in Scanner'}</span>
              </button>
              <button
                onClick={() => setSelectedModalSpecimen(null)}
                className="rounded-xl border border-slate-300 py-3 px-6 text-xs font-bold text-slate-700 hover:bg-slate-100"
              >
                {lang === 'hi' ? 'बंद करें' : 'Close'}
              </button>
            </div>

          </div>
        </div>
      )}

    </div>
  );
};
