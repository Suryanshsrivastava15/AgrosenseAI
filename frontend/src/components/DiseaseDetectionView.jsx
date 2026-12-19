import React, { useState, useEffect, useRef } from 'react';
import confetti from 'canvas-confetti';
import { 
  Sprout, 
  Upload, 
  Camera, 
  Trash2, 
  ThumbsUp, 
  ThumbsDown, 
  Scissors, 
  Droplet, 
  Repeat, 
  Search, 
  Lightbulb, 
  CheckSquare, 
  Check, 
  FileDown, 
  MessageSquare,
  Leaf,
  Apple,
  Carrot,
  ShieldCheck,
  Clock,
  Heart,
  Crosshair,
  ShieldAlert,
  Loader2,
  Sparkles,
  RefreshCw,
  FolderOpen,
  AlertCircle,
  AlertTriangle
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { similarCases } from '../data/agriData';
import { sampleScans } from '../data/sampleScans';
import { PdfReportModal } from './PdfReportModal';
import { api } from '../services/api';

export const DiseaseDetectionView = ({ 
  onOpenRagChat, 
  onStartCamera, 
  onReplaceImage,
  uploadedFile,
  uploadedPreviewUrl,
  onUploadNewFile
}) => {
  const { lang, t } = useLanguage();
  const fileInputRef = useRef(null);

  const [activeCategory, setActiveCategory] = useState('all'); // 'all' | 'leaves' | 'fruits' | 'vegetables'
  const [feedback, setFeedback] = useState(null); // 'correct' | 'wrong' | null
  const [isPdfModalOpen, setIsPdfModalOpen] = useState(false);
  const [selectedCase, setSelectedCase] = useState(similarCases[0]);
  const [activeRemedyType, setActiveRemedyType] = useState('organic'); // 'organic' | 'chemical'

  // Diagnostic state - initialized to null (ZERO hardcoded fallback)
  const [currentScanData, setCurrentScanData] = useState(null);
  const [scanError, setScanError] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisStep, setAnalysisStep] = useState('');
  const [analysisTime, setAnalysisTime] = useState('0.0s');
  const [localPreview, setLocalPreview] = useState(uploadedPreviewUrl || null);
  const [selectedCrop, setSelectedCrop] = useState('');
  const [activeFile, setActiveFile] = useState(uploadedFile || null);

  // When uploadedFile arrives from HomeView or Camera
  useEffect(() => {
    if (uploadedFile) {
      setActiveFile(uploadedFile);
      if (uploadedPreviewUrl) {
        setLocalPreview(uploadedPreviewUrl);
      }
      runDiagnosisScan(uploadedFile, selectedCrop, activeCategory);
    }
  }, [uploadedFile]);

  // Run real backend diagnosis scan via FastAPI (/api/detection/scan)
  const runDiagnosisScan = async (file, targetCrop = '', categoryToUse = '') => {
    if (!file) return;
    setActiveFile(file);
    const cat = categoryToUse || activeCategory;
    const catParam = cat === 'all' ? '' : cat;
    const cropHint = targetCrop !== undefined ? targetCrop : selectedCrop;

    setIsAnalyzing(true);
    setScanError(null);
    setFeedback(null);
    setAnalysisStep(lang === 'hi' ? 'नमूना सर्वर पर भेजा जा रहा है...' : 'Sending specimen to neural inference engine...');
    const startTime = Date.now();

    try {
      setTimeout(() => {
        setAnalysisStep(lang === 'hi' ? 'डीप कनवोल्यूशनल न्यूरल नेटवर्क (MobileNetV2) फॉरवर्ड पास...' : 'Deep Convolutional Neural Network forward pass...');
      }, 350);

      setTimeout(() => {
        setAnalysisStep(lang === 'hi' ? 'ICAR एवं FAO उपचार प्रोटोकॉल तैयार हो रहा है...' : 'Synthesizing ICAR & FAO agronomic remedies...');
      }, 700);

      const result = await api.scanImage(file, cropHint, catParam);
      const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
      setAnalysisTime(`${elapsed}s`);

      if (result.qualityStatus === 'error') {
        setScanError(result.warningMessage || 'AI model inference is currently unavailable.');
        setCurrentScanData(null);
      } else {
        setCurrentScanData(result);

        if (result.imageUrl && result.imageUrl.startsWith('/uploads')) {
          setLocalPreview(result.imageUrl);
        }

        try {
          confetti({
            particleCount: 70,
            spread: 65,
            origin: { y: 0.6 },
            colors: ['#10b981', '#34d399', '#059669']
          });
        } catch (e) {}
      }
    } catch (err) {
      console.error('[AgroSense] Live scan failed:', err);
      setScanError(err.message || 'Diagnostic backend unreachable. Please ensure the backend server is running on port 8000.');
      setCurrentScanData(null);
    } finally {
      setIsAnalyzing(false);
    }
  };

  // Handle local file selection from within this screen
  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      const preview = URL.createObjectURL(file);
      setLocalPreview(preview);
      if (onUploadNewFile) {
        onUploadNewFile(file);
      } else {
        runDiagnosisScan(file);
      }
      e.target.value = '';
    }
  };

  // Handle user feedback
  const handleFeedback = async (type) => {
    setFeedback(type);
    if (currentScanData?.id) {
      try {
        await api.submitFeedback(currentScanData.id, type);
      } catch (err) {
        console.warn('Feedback submission failed:', err);
      }
    }
    if (type === 'correct') {
      try {
        confetti({
          particleCount: 80,
          spread: 70,
          origin: { y: 0.6 },
          colors: ['#10b981', '#34d399', '#059669']
        });
      } catch (e) {}
    }
  };

  // Resolve active image URL safely
  const resolvedImageUrl = localPreview || currentScanData?.imageUrl || '';

  // Extract localized strings safely
  const displayCrop = currentScanData 
    ? (lang === 'hi' ? (currentScanData.cropHi || currentScanData.crop) : currentScanData.crop)
    : '';
  const displayDisease = currentScanData 
    ? (lang === 'hi' ? (currentScanData.diseaseNameHi || currentScanData.diseaseName) : currentScanData.diseaseName)
    : '';
  const displayPathogen = currentScanData?.pathogen || '';
  const displayPathogenType = currentScanData 
    ? (lang === 'hi' ? (currentScanData.pathogenTypeHi || currentScanData.pathogenType) : currentScanData.pathogenType)
    : '';
  const confidenceVal = Math.round(currentScanData?.confidence || 0);
  const severityVal = (currentScanData?.severity || 'moderate').toLowerCase();

  // Active remedies list safely
  const activeRemediesList = currentScanData ? (activeRemedyType === 'organic'
    ? ((lang === 'hi' && currentScanData.remedies?.organicHi?.length) 
        ? currentScanData.remedies.organicHi 
        : (currentScanData.remedies?.organic || []))
    : ((lang === 'hi' && currentScanData.remedies?.chemicalHi?.length) 
        ? currentScanData.remedies.chemicalHi 
        : (currentScanData.remedies?.chemical || []))) : [];

  return (
    <div className="space-y-6 pb-12">
      {/* Hidden File Input for Image Replacement */}
      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        className="hidden"
        onChange={handleFileChange}
      />
      
      {/* 1. TOP HEADER & CALLOUT */}
      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-gray-200 pb-5">
        <div>
          <h1 className="font-heading text-2xl sm:text-3xl font-black tracking-tight text-slate-900">
            {lang === 'hi' ? 'एआई फसल स्वास्थ्य स्कैनर' : 'AI Plant Health Scanner'}
          </h1>
          <p className="mt-1 text-xs sm:text-sm text-slate-600">
            {lang === 'hi' 
              ? 'रोगों को तुरंत पहचानने के लिए पत्तियों, फलों या सब्जियों की तस्वीर अपलोड करें।' 
              : 'Upload and analyze leaves, fruits or vegetables to detect diseases instantly with real neural inference.'}
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className="hidden sm:block font-serif italic text-emerald-700 text-xs sm:text-sm tracking-wide">
            Healthy Plants Happier People 🍃
          </div>
          <button
            onClick={() => fileInputRef.current?.click()}
            className="flex items-center gap-2 rounded-2xl border border-emerald-300 bg-emerald-50 px-3.5 py-2 text-xs font-bold text-emerald-800 shadow-sm hover:bg-emerald-100 transition-all active:scale-95 cursor-pointer"
          >
            <FolderOpen className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'नई तस्वीर अपलोड करें' : 'Upload New Specimen'}</span>
          </button>
        </div>
      </div>

      {/* 2. CATEGORY FILTER CHIPS & CROP SELECTOR */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-white p-3 rounded-2xl border border-gray-200/80 shadow-xs">
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => {
              setActiveCategory('all');
              if (activeFile) runDiagnosisScan(activeFile, selectedCrop, 'all');
            }}
            className={`flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-semibold transition-all cursor-pointer ${
              activeCategory === 'all'
                ? 'bg-emerald-600 text-white font-bold shadow-sm'
                : 'border border-gray-200 bg-slate-50 text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            <Sprout className="h-3.5 w-3.5" />
            <span>{lang === 'hi' ? 'सभी फसलें (All)' : 'All Botanical Classes'}</span>
          </button>

          <button
            onClick={() => {
              setActiveCategory('leaves');
              if (activeFile) runDiagnosisScan(activeFile, selectedCrop, 'leaves');
            }}
            className={`flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-semibold transition-all cursor-pointer ${
              activeCategory === 'leaves'
                ? 'bg-emerald-600 text-white font-bold shadow-sm'
                : 'border border-gray-200 bg-slate-50 text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            <Leaf className="h-3.5 w-3.5" />
            <span>{lang === 'hi' ? 'पत्तियां (Leaves)' : 'Leaves & Field Crops'}</span>
          </button>

          <button
            onClick={() => {
              setActiveCategory('fruits');
              if (activeFile) runDiagnosisScan(activeFile, selectedCrop, 'fruits');
            }}
            className={`flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-semibold transition-all cursor-pointer ${
              activeCategory === 'fruits'
                ? 'bg-emerald-600 text-white font-bold shadow-sm'
                : 'border border-gray-200 bg-slate-50 text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            <Apple className="h-3.5 w-3.5" />
            <span>{lang === 'hi' ? 'फल (Fruits)' : 'Fruits'}</span>
          </button>

          <button
            onClick={() => {
              setActiveCategory('vegetables');
              if (activeFile) runDiagnosisScan(activeFile, selectedCrop, 'vegetables');
            }}
            className={`flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-semibold transition-all cursor-pointer ${
              activeCategory === 'vegetables'
                ? 'bg-emerald-600 text-white font-bold shadow-sm'
                : 'border border-gray-200 bg-slate-50 text-slate-600 hover:border-emerald-300 hover:text-emerald-700'
            }`}
          >
            <Carrot className="h-3.5 w-3.5" />
            <span>{lang === 'hi' ? 'सब्जियां (Vegetables)' : 'Vegetables'}</span>
          </button>
        </div>

        {/* Target Crop Selector */}
        <div className="flex items-center gap-2">
          <label className="text-xs font-bold text-slate-600">
            {lang === 'hi' ? 'फसल:' : 'Target Crop:'}
          </label>
          <select
            value={selectedCrop}
            onChange={(e) => {
              const newCrop = e.target.value;
              setSelectedCrop(newCrop);
              if (activeFile) {
                runDiagnosisScan(activeFile, newCrop, activeCategory);
              }
            }}
            className="rounded-xl border border-gray-200 bg-slate-50 px-3 py-1.5 text-xs font-semibold text-slate-700 shadow-2xs focus:border-emerald-500 focus:bg-white focus:outline-none focus:ring-1 focus:ring-emerald-500 cursor-pointer"
          >
            <option value="">{lang === 'hi' ? '🔍 स्वतः पहचानें (Auto-Detect AI)' : '🔍 Auto-Detect Crop (AI)'}</option>
            <optgroup label={lang === 'hi' ? 'सब्जियां (Vegetables)' : 'Vegetables'}>
              <option value="Tomato">Tomato (टमाटर)</option>
              <option value="Potato">Potato (आलू)</option>
              <option value="Bhindi (Okra)">Bhindi / Okra (भिंडी)</option>
              <option value="Chilli">Chilli (हरी मिर्च)</option>
              <option value="Cauliflower">Cauliflower (फूलगोभी)</option>
              <option value="Cabbage">Cabbage (पत्तागोभी)</option>
              <option value="Bitter Gourd">Bitter Gourd / Lauki (करेला व लौकी)</option>
              <option value="Green Pea">Green Pea (मटर)</option>
              <option value="Ginger">Ginger / Turmeric (अदरक व हल्दी)</option>
              <option value="Carrot">Carrot (गाजर)</option>
              <option value="Spinach">Spinach (पालक)</option>
              <option value="Brinjal (Eggplant)">Brinjal / Eggplant (बैंगन)</option>
              <option value="Bell Pepper">Bell Pepper (शिमला मिर्च)</option>
              <option value="Cucumber">Cucumber (खीरा)</option>
            </optgroup>
            <optgroup label={lang === 'hi' ? 'फल (Fruits)' : 'Fruits'}>
              <option value="Mango">Mango (आम)</option>
              <option value="Papaya">Papaya (पपीता)</option>
              <option value="Guava">Guava (अमरूद)</option>
              <option value="Pomegranate">Pomegranate (अनार)</option>
              <option value="Watermelon">Watermelon (तरबूज)</option>
              <option value="Pineapple">Pineapple (अनानास)</option>
              <option value="Apple">Apple (सेब)</option>
              <option value="Banana">Banana (केला)</option>
              <option value="Strawberry">Strawberry (स्ट्रॉबेरी)</option>
              <option value="Grape">Grape (अंगूर)</option>
              <option value="Citrus">Citrus / Lemon / Orange (नींबू/संतरा)</option>
            </optgroup>
            <optgroup label={lang === 'hi' ? 'पत्तियां व फसलें (Leaves & Crops)' : 'Leaves & Field Crops'}>
              <option value="Corn">Corn / Maize (मक्का)</option>
              <option value="Rice">Rice / Paddy (धान/चावल)</option>
              <option value="Wheat">Wheat (गेहूं)</option>
              <option value="Cotton">Cotton (कपास)</option>
            </optgroup>
          </select>
        </div>
      </div>

      {/* 3. ERROR ALERT STATE */}
      {scanError && (
        <div className="rounded-3xl border border-rose-200 bg-rose-50/80 p-6 sm:p-8 text-center space-y-4">
          <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-rose-100 text-rose-600 border border-rose-200 shadow-sm">
            <AlertCircle className="h-7 w-7" />
          </div>
          <div className="max-w-md mx-auto">
            <h3 className="font-heading text-lg font-bold text-slate-900">
              {lang === 'hi' ? 'निदान विश्लेषण विफल रहा' : 'Diagnostic Analysis Failed'}
            </h3>
            <p className="mt-1.5 text-xs text-rose-700 leading-relaxed font-mono">
              {scanError}
            </p>
          </div>
          <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
            {activeFile && (
              <button
                onClick={() => runDiagnosisScan(activeFile, selectedCrop, activeCategory)}
                className="flex items-center gap-2 rounded-xl bg-rose-600 px-4 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-rose-700 transition-all active:scale-95 cursor-pointer"
              >
                <RefreshCw className="h-3.5 w-3.5" />
                <span>{lang === 'hi' ? 'पुनः प्रयास करें' : 'Retry Scan'}</span>
              </button>
            )}
            <button
              onClick={() => fileInputRef.current?.click()}
              className="flex items-center gap-2 rounded-xl border border-gray-300 bg-white px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-gray-50 transition-all shadow-sm cursor-pointer"
            >
              <FolderOpen className="h-3.5 w-3.5 text-emerald-600" />
              <span>{lang === 'hi' ? 'दूसरी तस्वीर चुनें' : 'Select Another Specimen'}</span>
            </button>
          </div>
        </div>
      )}

      {/* 4. EMPTY / UPLOAD PROMPT STATE (When no scan has been performed yet and not analyzing) */}
      {!currentScanData && !isAnalyzing && !scanError && (
        <div className="rounded-3xl border-2 border-dashed border-gray-200 bg-white p-8 sm:p-12 text-center space-y-6 shadow-sm">
          <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-emerald-50 text-emerald-600 border border-emerald-200">
            <Upload className="h-8 w-8" />
          </div>
          <div className="max-w-lg mx-auto space-y-2">
            <h2 className="font-heading text-xl sm:text-2xl font-black text-slate-900">
              {lang === 'hi' ? 'पादप रोग पहचान के लिए तस्वीर अपलोड करें' : 'Upload Plant Specimen for AI Diagnosis'}
            </h2>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              {lang === 'hi'
                ? 'पत्ती, फल या तने की स्पष्ट तस्वीर अपलोड करें। हमारा MobileNet-V2 न्यूरल मॉडल 38 पादप रोगों का वास्तविक समय में विश्लेषण करेगा।'
                : 'Upload a clear photograph of a diseased or healthy leaf, fruit, or foliage. Our MobileNet-V2 neural network will perform real-time multi-class pathology inference.'}
            </p>
          </div>

          <div className="flex flex-wrap items-center justify-center gap-3">
            <button
              onClick={() => fileInputRef.current?.click()}
              className="flex items-center gap-2 rounded-2xl bg-emerald-600 px-6 py-3 text-xs sm:text-sm font-bold text-white shadow-md hover:bg-emerald-700 transition-all active:scale-95 cursor-pointer"
            >
              <Upload className="h-4 w-4" />
              <span>{lang === 'hi' ? 'नमूना तस्वीर चुनें' : 'Select Specimen Photo'}</span>
            </button>
            <button
              onClick={onStartCamera}
              className="flex items-center gap-2 rounded-2xl border border-gray-300 bg-slate-50 px-5 py-3 text-xs sm:text-sm font-semibold text-slate-700 hover:bg-white hover:border-emerald-400 transition-all cursor-pointer"
            >
              <Camera className="h-4 w-4 text-emerald-600" />
              <span>{lang === 'hi' ? 'कैमरा खोलें' : 'Open Camera'}</span>
            </button>
          </div>

          {/* Benchmark Reference Sample Presets */}
          <div className="pt-6 border-t border-gray-100 max-w-3xl mx-auto">
            <div className="flex items-center justify-between mb-3 text-xs text-slate-500">
              <span className="font-semibold text-slate-700">
                {lang === 'hi' ? 'प्रशिक्षित पैथोलॉजी नमूने (Certified Training Specimens):' : 'Certified Training Pathology Specimens:'}
              </span>
              <span className="text-[10px] font-mono text-emerald-700 bg-emerald-50 border border-emerald-200 px-2 py-0.5 rounded-full font-semibold">
                {sampleScans.length} Real Specimens
              </span>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-2.5 max-h-72 overflow-y-auto pr-1">
              {(activeCategory === 'all' ? sampleScans : sampleScans.filter(s => s.category === activeCategory)).map((sample) => (
                <button
                  key={sample.id}
                  onClick={() => {
                    setCurrentScanData(sample);
                    setLocalPreview(sample.imageUrl);
                  }}
                  className="flex items-center gap-2.5 rounded-xl border border-gray-200 bg-white p-2.5 text-left hover:border-emerald-500 hover:shadow-sm hover:bg-emerald-50/30 transition-all cursor-pointer group"
                >
                  <img
                    src={sample.imageUrl}
                    alt={sample.crop}
                    className="h-10 w-10 rounded-lg object-cover border border-gray-200 shrink-0 group-hover:scale-105 transition-transform"
                  />
                  <div className="min-w-0 flex-1">
                    <p className="text-[11px] font-bold text-slate-800 truncate">
                      {lang === 'hi' ? sample.cropHi : sample.crop}
                    </p>
                    <p className="text-[10px] text-emerald-700 font-medium truncate">
                      {lang === 'hi' ? sample.diseaseNameHi : sample.diseaseName}
                    </p>
                  </div>
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* 5. ACTIVE ANALYSIS / INFERENCE STATE */}
      {isAnalyzing && (
        <div className="rounded-3xl border border-emerald-400/40 bg-slate-900 p-8 sm:p-12 text-center shadow-lg relative overflow-hidden">
          <div className="relative mb-4 flex h-16 w-16 mx-auto items-center justify-center rounded-2xl bg-emerald-500/20 text-emerald-400 border border-emerald-400/40">
            <Loader2 className="h-8 w-8 animate-spin" />
            <span className="absolute inset-0 animate-ping rounded-2xl bg-emerald-400/20"></span>
          </div>
          <h3 className="font-heading text-lg font-bold text-white">
            {lang === 'hi' ? 'एआई पैथोलॉजी विश्लेषण जारी...' : 'Neural Model Inference in Progress...'}
          </h3>
          <p className="mt-1 text-xs text-emerald-300 font-mono">
            {analysisStep}
          </p>
          <div className="mx-auto mt-6 max-w-sm">
            <div className="h-1.5 w-full overflow-hidden rounded-full bg-slate-800">
              <div className="h-full bg-gradient-to-r from-emerald-500 to-emerald-300 animate-pulse w-3/4" />
            </div>
            <div className="mt-2 text-center font-mono text-[10px] text-slate-400">
              MobileNet-V2 • 38 Botanical Pathology Classes
            </div>
          </div>
        </div>
      )}

      {/* 6. THREE-COLUMN CORE DIAGNOSIS SECTION (When currentScanData exists) */}
      {!isAnalyzing && currentScanData && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          
          {/* LEFT COLUMN: Scanned Image Preview Card */}
          <div className="lg:col-span-4 rounded-3xl border border-gray-200 bg-white p-4 sm:p-5 shadow-sm flex flex-col justify-between">
            <div>
              <div className="relative aspect-square w-full overflow-hidden rounded-2xl border border-gray-200 bg-gray-900">
                <img
                  src={resolvedImageUrl}
                  alt={displayCrop}
                  className="h-full w-full object-cover transition-opacity duration-300"
                />

                {/* Authentic Specimen Quality & Reticle Indicators */}
                {currentScanData.qualityStatus === 'failed' && (
                  <div className="absolute inset-0 bg-amber-950/40 backdrop-blur-[2px] flex flex-col items-center justify-center p-4 text-center">
                    <div className="rounded-full bg-amber-500/20 p-2 text-amber-400 border border-amber-500/30 mb-2">
                      <AlertTriangle className="h-6 w-6" />
                    </div>
                    <span className="text-xs font-bold text-white">
                      {lang === 'hi' ? 'छवि गुणवत्ता अपर्याप्त' : 'Quality Warning'}
                    </span>
                    <p className="text-[10px] text-amber-200 mt-1 max-w-xs">
                      {currentScanData.warningMessage}
                    </p>
                  </div>
                )}

                {/* Status Badge */}
                <div className="absolute top-3 right-3 flex items-center gap-1.5 rounded-full border border-emerald-200 bg-white/90 px-2.5 py-1 text-[10px] font-semibold text-emerald-700 backdrop-blur-md shadow-sm">
                  <Sprout className="h-3 w-3 text-emerald-600" />
                  <span>{lang === 'hi' ? 'स्कैन पूरा हुआ' : 'Inference Verified'}</span>
                </div>
              </div>

              <div className="mt-3 flex items-center justify-between px-1 text-xs text-slate-500">
                <div className="flex items-center gap-2 truncate">
                  <Leaf className="h-3.5 w-3.5 text-slate-400" />
                  <span className="truncate text-slate-800 font-medium">
                    {activeFile ? activeFile.name : (currentScanData.name || 'specimen.jpg')}
                  </span>
                </div>
                <span className="text-[10px] text-slate-400 font-mono">
                  {activeFile ? `${(activeFile.size / 1024).toFixed(0)} KB` : 'Real Specimen'}
                </span>
              </div>
            </div>

            <div className="mt-4 grid grid-cols-2 gap-2.5 pt-3 border-t border-gray-100">
              <button
                onClick={() => fileInputRef.current?.click()}
                className="flex items-center justify-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 py-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 transition-all cursor-pointer active:scale-95"
              >
                <Upload className="h-3.5 w-3.5 text-emerald-600" />
                <span>{lang === 'hi' ? 'तस्वीर बदलें' : 'Replace Image'}</span>
              </button>

              <button
                onClick={onStartCamera}
                className="flex items-center justify-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 py-2.5 text-xs font-semibold text-slate-700 hover:border-emerald-300 hover:text-emerald-700 transition-all active:scale-95 cursor-pointer"
              >
                <Camera className="h-3.5 w-3.5 text-emerald-600" />
                <span>{lang === 'hi' ? 'कैमरा' : 'Use Camera'}</span>
              </button>
            </div>
          </div>

          {/* MIDDLE COLUMN: AI Analysis Result Card */}
          <div className="lg:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 sm:p-6 shadow-sm flex flex-col justify-between space-y-4">
            <div>
              <div className="flex items-center justify-between border-b border-gray-100 pb-3">
                <div className="flex items-center gap-2 text-xs font-bold text-slate-900">
                  <Sprout className="h-4 w-4 text-emerald-600" />
                  <span>{lang === 'hi' ? 'एआई विश्लेषण परिणाम' : 'AI Analysis Result'}</span>
                </div>
                <span className="text-[10px] font-mono rounded-md bg-slate-100 text-slate-600 px-2 py-0.5 border border-slate-200">
                  {currentScanData.modelVersion || 'leaf-mobilenet-v1'}
                </span>
              </div>

              <div className="mt-4 flex items-start justify-between gap-3">
                <div className="flex items-start gap-3">
                  <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-rose-50 text-rose-600 border border-rose-200 shrink-0">
                    <Carrot className="h-5 w-5" />
                  </div>
                  <div>
                    <h3 className="font-heading text-xl font-bold text-slate-900">
                      {displayDisease}
                    </h3>
                    <p className="text-xs italic font-mono text-slate-500">
                      {displayPathogen}
                    </p>
                    <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
                      <span className="inline-block rounded-md bg-rose-50 border border-rose-200 px-2 py-0.5 text-[10px] font-semibold text-rose-700">
                        {displayPathogenType}
                      </span>
                      {currentScanData.uncertain && (
                        <span className="inline-flex items-center gap-1 rounded-md bg-amber-50 border border-amber-200 px-2 py-0.5 text-[10px] font-semibold text-amber-800">
                          <AlertTriangle className="h-3 w-3 text-amber-600 shrink-0" />
                          <span>{lang === 'hi' ? 'संदेहजनक' : 'Uncertain'}</span>
                        </span>
                      )}
                    </div>
                  </div>
                </div>

                {/* Glowing Circular Confidence Gauge */}
                <div className="relative h-16 w-16 shrink-0 flex items-center justify-center">
                  <svg className="h-full w-full -rotate-90" viewBox="0 0 36 36">
                    <path
                      className="text-gray-200"
                      strokeWidth="3.5"
                      stroke="currentColor"
                      fill="none"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path
                      className="text-emerald-600 transition-all duration-700"
                      strokeDasharray={`${confidenceVal}, 100`}
                      strokeLinecap="round"
                      strokeWidth="3.5"
                      stroke="currentColor"
                      fill="none"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <div className="absolute text-center">
                    <span className="font-heading text-xs font-black text-slate-900 block leading-none">
                      {confidenceVal}%
                    </span>
                    <span className="text-[8px] text-slate-500 block mt-0.5">Score</span>
                  </div>
                </div>
              </div>

              {/* DYNAMIC TOP-3 DIFFERENTIAL PREDICTIONS (NEURAL SOFTMAX SPREAD) */}
              {currentScanData.topPredictions && currentScanData.topPredictions.length > 0 && (
                <div className="mt-4 rounded-2xl border border-gray-200 bg-gray-50/90 p-3.5 space-y-2">
                  <div className="flex items-center justify-between text-xs font-bold text-slate-800">
                    <span className="flex items-center gap-1.5">
                      <Sparkles className="h-3.5 w-3.5 text-emerald-600" />
                      {lang === 'hi' ? 'संभावित रोग वितरण (शीर्ष ३)' : 'Top-3 Differential Diagnoses'}
                    </span>
                    <span className="text-[10px] font-mono text-slate-500">Softmax Model Probabilities</span>
                  </div>
                  <div className="space-y-2 pt-1">
                    {currentScanData.topPredictions.slice(0, 3).map((pred, idx) => (
                      <div key={idx} className="space-y-1">
                        <div className="flex items-center justify-between text-xs">
                          <span className="font-semibold text-slate-700 truncate max-w-[210px]">
                            <span className="font-mono text-slate-400 mr-1.5">#{idx + 1}</span>
                            {pred.crop} — {pred.diseaseName}
                          </span>
                          <span className={`font-mono text-xs font-bold ${idx === 0 ? 'text-emerald-700' : 'text-slate-600'}`}>
                            {pred.probability}%
                          </span>
                        </div>
                        <div className="h-1.5 w-full rounded-full bg-gray-200 overflow-hidden">
                          <div
                            className={`h-full rounded-full transition-all duration-500 ${
                              idx === 0 ? 'bg-emerald-500' : idx === 1 ? 'bg-amber-400' : 'bg-slate-400'
                            }`}
                            style={{ width: `${Math.min(100, Math.max(2, pred.probability))}%` }}
                          />
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              <p className="mt-4 text-xs text-slate-600 leading-relaxed">
                {lang === 'hi'
                  ? `${displayCrop} में ${displayDisease} की पहचान हुई है। उपयुक्त समय पर जैविक या कवकनाशी उपचार द्वारा इसे नियंत्रित करें और फसल चक्र का पालन करें।`
                  : `${displayDisease} diagnosed on ${displayCrop}. Prompt intervention with recommended bio-fungicide or IPM protocol will arrest secondary spread.`}
              </p>

              <div className="mt-4 space-y-2 rounded-2xl border border-gray-200 bg-gray-50 p-3.5 text-xs">
                <div className="flex items-center gap-1.5 font-bold text-slate-800 border-b border-gray-200 pb-2 mb-2">
                  <Clock className="h-3.5 w-3.5 text-emerald-600" />
                  <span>Detection Details</span>
                </div>

                <div className="flex items-center justify-between text-slate-600">
                  <span className="flex items-center gap-1.5"><Heart className="h-3 w-3 text-emerald-600" /> Crop</span>
                  <span className="font-semibold text-slate-900">{displayCrop}</span>
                </div>
                <div className="flex items-center justify-between text-slate-600">
                  <span className="flex items-center gap-1.5"><Crosshair className="h-3 w-3 text-emerald-600" /> {lang === 'hi' ? 'प्रभावित भाग' : 'Affected Part'}</span>
                  <span className="font-semibold text-slate-900">
                    {displayCrop === 'Potato' && !displayDisease.toLowerCase().includes('foliage')
                      ? (lang === 'hi' ? 'आलू कंद (Potato Tuber)' : 'Tuber / Root Tissue')
                      : activeCategory === 'fruits'
                      ? (lang === 'hi' ? 'फल एवं पत्ती' : 'Fruit / Foliage')
                      : (lang === 'hi' ? 'पत्ती ऊतक (Foliage)' : 'Foliage / Leaf Tissue')}
                  </span>
                </div>
                <div className="flex items-center justify-between text-slate-600">
                  <span className="flex items-center gap-1.5"><ShieldAlert className="h-3 w-3 text-emerald-600" /> Pathogen Class</span>
                  <span className="font-semibold text-slate-900">{displayPathogenType}</span>
                </div>
                <div className="flex items-center justify-between text-slate-600">
                  <span className="flex items-center gap-1.5"><ShieldCheck className="h-3 w-3 text-emerald-600" /> Severity</span>
                  <span className={`rounded-md px-2 py-0.5 text-[10px] font-bold ${
                    severityVal === 'critical' || severityVal === 'severe'
                      ? 'bg-rose-100 text-rose-800'
                      : severityVal === 'mild' || severityVal === 'healthy'
                      ? 'bg-emerald-100 text-emerald-800'
                      : 'bg-amber-100 text-amber-800'
                  }`}>
                    {severityVal.toUpperCase()}
                  </span>
                </div>
                <div className="flex items-center justify-between text-slate-600">
                  <span className="flex items-center gap-1.5"><Clock className="h-3 w-3 text-emerald-600" /> Analysis Time</span>
                  <span className="font-semibold text-slate-900 font-mono">{analysisTime}</span>
                </div>
              </div>
            </div>

            <div className="pt-2">
              <div className="text-center text-[11px] font-semibold text-slate-500 mb-2">
                {lang === 'hi' ? 'क्या यह परिणाम सही है?' : 'Is this result accurate?'}
              </div>
              <div className="grid grid-cols-2 gap-2.5">
                <button
                  onClick={() => handleFeedback('correct')}
                  className={`flex items-center justify-center gap-1.5 rounded-xl border py-2 text-xs font-bold transition-all active:scale-95 cursor-pointer ${
                    feedback === 'correct'
                      ? 'border-emerald-600 bg-emerald-600 text-white shadow-sm'
                      : 'border-emerald-200 bg-emerald-50 text-emerald-700 hover:bg-emerald-100'
                  }`}
                >
                  <ThumbsUp className="h-3.5 w-3.5" />
                  <span>{lang === 'hi' ? 'सही है' : 'Correct'}</span>
                </button>

                <button
                  onClick={() => handleFeedback('wrong')}
                  className={`flex items-center justify-center gap-1.5 rounded-xl border py-2 text-xs font-bold transition-all active:scale-95 cursor-pointer ${
                    feedback === 'wrong'
                      ? 'border-rose-600 bg-rose-600 text-white shadow-sm'
                      : 'border-rose-200 bg-rose-50 text-rose-700 hover:bg-rose-100'
                  }`}
                >
                  <ThumbsDown className="h-3.5 w-3.5" />
                  <span>{lang === 'hi' ? 'गलत है' : 'Wrong'}</span>
                </button>
              </div>
            </div>
          </div>

          {/* RIGHT COLUMN: Step-by-Step Remedy Guide */}
          <div className="lg:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 sm:p-6 shadow-sm flex flex-col justify-between space-y-4">
            <div>
              <div className="flex items-center justify-between border-b border-gray-100 pb-3 mb-3">
                <div className="flex items-center gap-2 text-xs font-bold text-slate-900">
                  <Sprout className="h-4 w-4 text-emerald-600" />
                  <span>{lang === 'hi' ? 'उपचार गाइड' : 'Remedy & Advisory'}</span>
                </div>
                
                {/* Remedy Tab Toggle */}
                <div className="flex items-center gap-1 bg-gray-100 p-1 rounded-lg">
                  <button
                    onClick={() => setActiveRemedyType('organic')}
                    className={`px-2 py-0.5 text-[10px] font-bold rounded-md transition-all cursor-pointer ${
                      activeRemedyType === 'organic'
                        ? 'bg-emerald-600 text-white shadow-xs'
                        : 'text-slate-600 hover:text-slate-900'
                    }`}
                  >
                    {lang === 'hi' ? 'जैविक' : 'Organic'}
                  </button>
                  <button
                    onClick={() => setActiveRemedyType('chemical')}
                    className={`px-2 py-0.5 text-[10px] font-bold rounded-md transition-all cursor-pointer ${
                      activeRemedyType === 'chemical'
                        ? 'bg-emerald-600 text-white shadow-xs'
                        : 'text-slate-600 hover:text-slate-900'
                    }`}
                  >
                    {lang === 'hi' ? 'रासायनिक' : 'Chemical'}
                  </button>
                </div>
              </div>

              <div className="space-y-3 text-xs max-h-72 overflow-y-auto pr-1">
                {activeRemediesList.length > 0 ? (
                  activeRemediesList.map((step, idx) => (
                    <div key={idx} className="flex items-start gap-3">
                      <div className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-emerald-600 font-bold text-white text-[11px] shadow-sm">
                        {idx + 1}
                      </div>
                      <div className="space-y-0.5">
                        <p className="text-[11px] text-slate-700 leading-relaxed font-medium">
                          {step}
                        </p>
                      </div>
                    </div>
                  ))
                ) : (
                  <div className="text-center py-4 text-slate-400 text-xs">
                    No specific remedies recorded for this stage.
                  </div>
                )}
              </div>
            </div>

            <div className="rounded-2xl border border-emerald-200 bg-emerald-50/60 p-3.5 flex items-start gap-2.5 text-xs">
              <Lightbulb className="h-4 w-4 text-emerald-600 shrink-0 mt-0.5" />
              <div>
                <span className="font-bold text-slate-900 block">
                  {lang === 'hi' ? 'कृषि विशेषज्ञ सलाह' : 'Agronomic Pro Tip'}
                </span>
                <p className="text-[11px] text-slate-600 mt-0.5">
                  {lang === 'hi'
                    ? 'निचली पत्तियों की 15 सेमी तक छंटाई करें ताकि मिट्टी से फंगल बीजाणु बारिश के छींटों से न फैलें।'
                    : 'Prune lower leaves up to 15cm from soil level to eliminate splash-borne inoculant cycles.'}
                </p>
              </div>
            </div>
          </div>

        </div>
      )}

      {/* 7. BOTTOM MODULES (When currentScanData exists) */}
      {!isAnalyzing && currentScanData && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          
          {/* Module 1: Disease Severity */}
          <div className="lg:col-span-3 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-bold text-slate-900 mb-4">
                <ShieldAlert className="h-4 w-4 text-amber-500" />
                <span>Disease Severity <span className="text-slate-400 font-normal">(AI Estimate)</span></span>
              </div>

              <div className="flex items-end justify-between gap-3 h-28 px-4 pt-4 border-b border-gray-100 pb-2">
                <div className="flex flex-col items-center gap-1.5 flex-1">
                  <div className={`w-full h-8 rounded-lg ${severityVal === 'mild' ? 'bg-emerald-400' : 'bg-gray-100'}`} />
                  <span className="text-[10px] text-slate-500 font-medium">Low</span>
                </div>
                <div className="flex flex-col items-center gap-1.5 flex-1">
                  <div className={`w-full h-16 rounded-lg ${severityVal === 'moderate' ? 'bg-amber-400 shadow-sm' : 'bg-gray-100'}`} />
                  <span className="text-[10px] text-amber-700 font-bold">Moderate</span>
                </div>
                <div className="flex flex-col items-center gap-1.5 flex-1">
                  <div className={`w-full h-24 rounded-lg ${severityVal === 'severe' || severityVal === 'critical' ? 'bg-rose-500 shadow-sm' : 'bg-gray-100'}`} />
                  <span className="text-[10px] text-rose-700 font-bold">High</span>
                </div>
              </div>
            </div>

            <div className="mt-3 text-[11px] text-slate-600 flex items-center justify-between">
              <span>Canopy Impact</span>
              <span className="text-amber-700 font-semibold font-mono">
                {currentScanData.spreadRisk || 'Stage 2 Inoculation'}
              </span>
            </div>
          </div>

          {/* Module 2: Similar Cases */}
          <div className="lg:col-span-5 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm">
            <div className="flex items-center gap-2 text-xs font-bold text-slate-900 mb-4">
              <Sprout className="h-4 w-4 text-emerald-600" />
              <span>Similar Botanical Cases</span>
            </div>

            <div className="grid grid-cols-4 gap-2.5">
              {similarCases.map((sc) => (
                <div
                  key={sc.id}
                  onClick={() => setSelectedCase(sc)}
                  className={`rounded-xl border p-1.5 text-center cursor-pointer transition-all ${
                    selectedCase.id === sc.id
                      ? 'border-emerald-500 bg-emerald-50 shadow-sm'
                      : 'border-gray-200 bg-gray-50 hover:border-gray-300'
                  }`}
                >
                  <img
                    src={sc.image}
                    alt={sc.name}
                    className="aspect-square w-full rounded-lg object-cover"
                  />
                  <div className="mt-1.5 truncate text-[11px] font-bold text-slate-800">
                    {lang === 'hi' ? sc.nameHi : sc.name}
                  </div>
                  <div className="text-[10px] text-emerald-600 font-mono">
                    {sc.match}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Module 3: Prevention Tips Checklist & Download PDF Button */}
          <div className="lg:col-span-4 rounded-3xl border border-gray-200 bg-white p-5 shadow-sm flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-bold text-slate-900 mb-3">
                <CheckSquare className="h-4 w-4 text-emerald-600" />
                <span>{lang === 'hi' ? 'रोकथाम के उपाय' : 'Prevention Protocol'}</span>
              </div>

              <ul className="space-y-1.5 text-xs text-slate-600">
                {(currentScanData.remedies?.prevention?.length ? currentScanData.remedies.prevention.slice(0, 5) : [
                  "Use certified disease-free seeds & cultivars",
                  "Ensure drip irrigation to prevent foliar wetness",
                  "Maintain field sanitation and destroy plant debris",
                  "Implement 3-year crop rotation schedule",
                  "Regularly scout leaves in early mornings"
                ]).map((tip, i) => (
                  <li key={i} className="flex items-center gap-2">
                    <Check className="h-3.5 w-3.5 text-emerald-600 shrink-0" />
                    <span className="truncate">{tip}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="mt-4 pt-3 border-t border-gray-100 flex items-center gap-2">
              <button
                onClick={() => setIsPdfModalOpen(true)}
                className="flex-1 flex items-center justify-center gap-2 rounded-xl bg-emerald-600 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-emerald-700 transition-all active:scale-95 cursor-pointer"
              >
                <FileDown className="h-4 w-4" />
                <span>{lang === 'hi' ? 'पीडीएफ रिपोर्ट डाउनलोड करें' : 'Download PDF Report'}</span>
              </button>
              <button
                onClick={() => onOpenRagChat(currentScanData)}
                className="flex items-center justify-center p-2.5 rounded-xl border border-gray-200 bg-gray-50 text-slate-600 hover:text-emerald-700 hover:border-emerald-300 transition-all cursor-pointer"
                title="Consult RAG Assistant"
              >
                <MessageSquare className="h-4 w-4 text-emerald-600" />
              </button>
            </div>
          </div>

        </div>
      )}

      {/* PDF CLINICAL REPORT MODAL */}
      <PdfReportModal
        isOpen={isPdfModalOpen}
        onClose={() => setIsPdfModalOpen(false)}
        scanData={currentScanData || sampleScans[0]}
        imagePreview={localPreview || currentScanData?.imageUrl}
      />

    </div>
  );
};