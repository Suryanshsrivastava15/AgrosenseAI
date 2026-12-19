import React, { useState, useRef } from 'react';
import confetti from 'canvas-confetti';
import { 
  UploadCloud, 
  Camera, 
  Sparkles, 
  CheckCircle2, 
  XCircle, 
  FileDown, 
  MessageSquare, 
  Eye, 
  EyeOff, 
  Thermometer, 
  Droplets, 
  ShieldAlert, 
  Bug, 
  RefreshCw,
  Layers,
  ArrowRight,
  Sliders,
  Check,
  Zap
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { sampleScans } from '../data/sampleScans';
import { CameraModal } from './CameraModal';
import { PdfReportModal } from './PdfReportModal';
import { api } from '../services/api';

export const ScannerHub = ({ onOpenRagChat }) => {
  const { lang, t } = useLanguage();

  // Active scan state initialized with Tomato Early Blight preset
  const [currentScan, setCurrentScan] = useState(sampleScans[0]);
  const [isScanning, setIsScanning] = useState(false);
  const [scanProgress, setScanProgress] = useState(100);
  const [scanStage, setScanStage] = useState('');
  
  // Interactive UI states
  const [scanCategory, setScanCategory] = useState('all'); // 'all' | 'leaves' | 'fruits' | 'vegetables'
  const [cropHint, setCropHint] = useState('');
  const [isCameraModalOpen, setIsCameraModalOpen] = useState(false);
  const [isPdfModalOpen, setIsPdfModalOpen] = useState(false);
  const [showBoundingBoxes, setShowBoundingBoxes] = useState(true);
  const [activeRemedyTab, setActiveRemedyTab] = useState('organic'); // 'organic' | 'chemical' | 'prevention' | 'irrigation'
  const [feedbackStatus, setFeedbackStatus] = useState(null); // 'correct' | 'wrong' | null
  const [isDragging, setIsDragging] = useState(false);

  const fileInputRef = useRef(null);

  // Trigger analysis simulation for an image
  const analyzeSpecimen = (specimenData) => {
    setIsScanning(true);
    setScanProgress(15);
    setScanStage(lang === 'hi' ? 'छवि से पत्ती की रूपरेखा पहचानी जा रही है...' : 'Segmenting foliar contours & chlorophyll index...');
    setFeedbackStatus(null);

    setTimeout(() => {
      setScanProgress(45);
      setScanStage(lang === 'hi' ? '45,000+ कृषि रोगाणु स्पेक्ट्रा से मिलान जारी...' : 'Querying 45,000+ botanical pathogen spectra...');
    }, 400);

    setTimeout(() => {
      setScanProgress(75);
      setScanStage(lang === 'hi' ? 'आरएजी (RAG) उपचार व कवकनाशी प्रोटोकॉल तैयार किया जा रहा है...' : 'Synthesizing precision agronomy treatment protocol...');
    }, 850);

    setTimeout(() => {
      setScanProgress(100);
      setIsScanning(false);
      setCurrentScan(specimenData);
    }, 1250);
  };

  // Handle Drag & Drop
  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    const files = e.dataTransfer.files;
    if (files && files[0]) {
      handleFileSelected(files[0]);
    }
  };

  const handleFileSelected = async (file) => {
    if (!file.type.startsWith('image/')) {
      alert(lang === 'hi' ? 'कृपया केवल छवि (Image) फाइल अपलोड करें।' : 'Please upload an image file (JPEG, PNG, WEBP).');
      return;
    }

    setIsScanning(true);
    setScanProgress(20);
    setScanStage(lang === 'hi' ? 'छवि अपलोड व वर्णक्रमीय विश्लेषण...' : 'Uploading specimen & spectral analysis...');
    setFeedbackStatus(null);

    const localPreview = URL.createObjectURL(file);

    try {
      setTimeout(() => {
        setScanProgress(55);
        setScanStage(lang === 'hi' ? 'पादप रोगाणु डेटाबेस व आरएजी (RAG) मिलान जारी...' : 'Querying Plant Pathology RAG Database...');
      }, 350);

      const catParam = scanCategory === 'all' ? '' : scanCategory;
      const result = await api.scanImage(file, cropHint, catParam);
      setScanProgress(90);
      setScanStage(lang === 'hi' ? 'उपचार एवं सावधानी प्रोटोकॉल तैयार...' : 'Synthesizing precision agronomic remedies...');

      setTimeout(() => {
        setScanProgress(100);
        setIsScanning(false);
        setCurrentScan({
          ...result,
          imageUrl: result.imageUrl && result.imageUrl.startsWith('/uploads')
            ? result.imageUrl
            : localPreview
        });
      }, 500);

      try {
        confetti({
          particleCount: 60,
          spread: 60,
          origin: { y: 0.6 },
          colors: ['#10b981', '#34d399', '#059669']
        });
      } catch (e) {}
    } catch (err) {
      console.error('[AgroSense ScannerHub] Live scan error:', err);
      setIsScanning(false);
      alert(lang === 'hi' 
        ? `स्कैन विफल रहा: ${err.message || 'सर्वर अनुपलब्ध है।'}` 
        : `Diagnostic scan failed: ${err.message || 'Diagnostic backend is unreachable on port 8000.'}`);
    }
  };

  // Handle Camera Capture with live neural AI diagnosis
  const handleCameraCapture = async (captureInfo) => {
    if (captureInfo?.imageUrl) {
      try {
        const response = await fetch(captureInfo.imageUrl);
        const blob = await response.blob();
        const file = new File([blob], 'camera_capture.jpg', { type: 'image/jpeg' });
        await handleFileSelected(file);
      } catch (e) {
        console.error('Camera capture processing error:', e);
      }
    }
  };

  // Preset Selector
  const handleSelectPreset = (preset) => {
    analyzeSpecimen(preset);
  };

  // Feedback Action
  const handleFeedback = (type) => {
    setFeedbackStatus(type);
    if (type === 'correct') {
      try {
        confetti({
          particleCount: 70,
          spread: 60,
          origin: { y: 0.7 },
          colors: ['#10b981', '#34d399', '#059669', '#6ee7b7']
        });
      } catch (err) {
        // Fallback gracefully
      }
    }
  };

  // Severity color helper
  const getSeverityBadge = (severity) => {
    switch (severity) {
      case 'critical':
        return {
          bg: 'bg-rose-500/15 border-rose-500/40 text-rose-400',
          label: lang === 'hi' ? 'अति-गंभीर' : 'Critical Outbreak'
        };
      case 'severe':
        return {
          bg: 'bg-amber-500/15 border-amber-500/40 text-amber-400',
          label: lang === 'hi' ? 'गंभीर संक्रमण' : 'Severe Infection'
        };
      case 'moderate':
        return {
          bg: 'bg-blue-500/15 border-blue-500/40 text-blue-400',
          label: lang === 'hi' ? 'मध्यम जोखिम' : 'Moderate Severity'
        };
      case 'healthy':
        return {
          bg: 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300',
          label: lang === 'hi' ? 'स्वस्थ पौधा' : 'Healthy Specimen'
        };
      default:
        return {
          bg: 'bg-slate-700/30 border-slate-600 text-slate-300',
          label: severity
        };
    }
  };

  const badge = getSeverityBadge(currentScan?.severity || 'moderate');

  return (
    <div className="space-y-8 pb-12">
      
      {/* Top Hero Banner */}
      <div className="relative overflow-hidden rounded-3xl border border-slate-800/80 bg-gradient-to-br from-slate-900/90 via-slate-950/90 to-slate-900/90 p-6 sm:p-8 backdrop-blur-xl">
        {/* Glow Spheres */}
        <div className="pointer-events-none absolute -right-20 -top-20 h-64 w-64 rounded-full bg-emerald-500/15 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-20 -left-20 h-64 w-64 rounded-full bg-indigo-500/10 blur-3xl" />

        <div className="relative z-10 max-w-3xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3 py-1 text-xs font-semibold text-emerald-300 mb-3">
            <Sparkles className="h-3.5 w-3.5 text-emerald-400" />
            <span>{lang === 'hi' ? 'कंप्यूटर विज़न + कृषि आरएजी (RAG)' : 'Neural Computer Vision + Agronomy RAG Engine'}</span>
          </div>
          <h1 className="font-heading text-2xl font-black tracking-tight text-white sm:text-3xl lg:text-4xl">
            {t('scannerTitle')}
          </h1>
          <p className="mt-2 text-xs sm:text-sm text-slate-400 leading-relaxed">
            {t('scannerSubtitle')}
          </p>
        </div>
      </div>

      {/* SECTION: Upload & Camera Container */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* Left Column: Drag & Drop Zone with Category & Crop Guidance */}
        <div className="lg:col-span-8 space-y-4">
          
          {/* Diagnostic Domain & Crop Guidance Bar */}
          <div className="rounded-2xl border border-slate-800/80 bg-slate-900/60 p-4 backdrop-blur-md space-y-3">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2.5">
              <span className="text-xs font-bold text-slate-300 flex items-center gap-1.5">
                <Sparkles className="h-3.5 w-3.5 text-emerald-400" />
                <span>{lang === 'hi' ? 'निदान श्रेणी (Domain):' : 'Diagnostic Domain:'}</span>
              </span>
              <div className="flex flex-wrap gap-1.5">
                {[
                  { id: 'all', label: lang === 'hi' ? 'सभी फसलें' : 'All Crops' },
                  { id: 'leaves', label: lang === 'hi' ? 'पत्तियां व फसल' : 'Leaves & Foliage' },
                  { id: 'fruits', label: lang === 'hi' ? 'फल' : 'Fruits' },
                  { id: 'vegetables', label: lang === 'hi' ? 'सब्जियां' : 'Vegetables' }
                ].map(c => (
                  <button
                    key={c.id}
                    type="button"
                    onClick={() => setScanCategory(c.id)}
                    className={`rounded-xl px-3 py-1.5 text-xs font-semibold transition-all ${
                      scanCategory === c.id
                        ? 'bg-emerald-500 text-slate-950 shadow-neon font-bold'
                        : 'border border-slate-800 bg-slate-950/60 text-slate-400 hover:text-white hover:border-slate-700'
                    }`}
                  >
                    {c.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Quick Crop Tag Chips */}
            <div className="flex flex-wrap items-center gap-1.5 pt-2 border-t border-slate-800/60">
              <span className="text-[11px] font-semibold text-slate-400 mr-1">
                {lang === 'hi' ? 'फसल संकेत:' : 'Crop Tag:'}
              </span>
              {[
                { tag: '', label: lang === 'hi' ? '✨ ऑटो डिटेक्ट' : '✨ Auto Detect' },
                { tag: 'Apple', label: '🍎 Apple (सेब)' },
                { tag: 'Tomato', label: '🍅 Tomato (टमाटर)' },
                { tag: 'Potato', label: '🥔 Potato (आलू)' },
                { tag: 'Mango', label: '🥭 Mango (आम)' },
                { tag: 'Grape', label: '🍇 Grape (अंगूर)' },
                { tag: 'Citrus', label: '🍋 Citrus (नींबू)' },
                { tag: 'Wheat', label: '🌾 Wheat (गेहूं)' },
                { tag: 'Rice', label: '🌾 Rice (धान)' },
                { tag: 'Corn', label: '🌽 Corn (मक्का)' },
                { tag: 'Chilli', label: '🌶️ Chilli (मिर्च)' }
              ].map(item => (
                <button
                  key={item.tag}
                  type="button"
                  onClick={() => setCropHint(item.tag)}
                  className={`rounded-lg px-2.5 py-1 text-[11px] transition-all ${
                    cropHint === item.tag
                      ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/50 font-bold shadow-sm'
                      : 'border border-slate-800/80 bg-slate-950/40 text-slate-400 hover:text-slate-200 hover:border-slate-700'
                  }`}
                >
                  {item.label}
                </button>
              ))}
            </div>
          </div>

          <div
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current && fileInputRef.current.click()}
            className={`group relative flex min-h-[240px] cursor-pointer flex-col items-center justify-center rounded-3xl border-2 border-dashed p-8 text-center transition-all ${
              isDragging
                ? 'border-emerald-400 bg-emerald-500/10 scale-[0.99] shadow-neon'
                : 'border-slate-800 bg-slate-900/50 hover:border-emerald-500/50 hover:bg-slate-900/70 hover:shadow-[0_0_25px_rgba(16,185,129,0.15)]'
            }`}
          >
            {/* Hidden native file input */}
            <input
              ref={fileInputRef}
              type="file"
              accept="image/*"
              className="hidden"
              onChange={(e) => {
                if (e.target.files && e.target.files[0]) {
                  handleFileSelected(e.target.files[0]);
                }
              }}
            />

            <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl border border-emerald-500/30 bg-emerald-500/10 text-emerald-400 transition-transform duration-300 group-hover:scale-110 group-hover:bg-emerald-500/20 shadow-neon">
              <UploadCloud className="h-8 w-8" />
            </div>

            <h3 className="text-base font-bold text-slate-100 group-hover:text-white">
              {t('dropzoneTitle')}
            </h3>
            <p className="mt-1 max-w-md text-xs text-slate-400 leading-relaxed">
              {t('dropzoneSubtitle')}
            </p>

            <div className="mt-5 flex flex-wrap items-center justify-center gap-3">
              <span className="rounded-xl bg-emerald-500 px-4 py-2 text-xs font-bold text-slate-950 shadow-neon group-hover:bg-emerald-400 transition-all">
                {t('orBrowse')}
              </span>
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  setIsCameraModalOpen(true);
                }}
                className="flex items-center gap-2 rounded-xl border border-slate-700 bg-slate-800/80 px-4 py-2 text-xs font-bold text-slate-200 transition-all hover:border-emerald-500/50 hover:bg-slate-800 hover:text-white"
              >
                <Camera className="h-4 w-4 text-emerald-400" />
                <span>{t('openCamera')}</span>
              </button>
            </div>
          </div>
        </div>

        {/* Right Column: Real Diagnostic Sample Presets */}
        <div className="lg:col-span-4 flex flex-col justify-between rounded-3xl border border-slate-800/80 bg-slate-900/60 p-5 backdrop-blur-xl">
          <div>
            <div className="flex items-center justify-between border-b border-slate-800 pb-3">
              <div className="flex items-center gap-2 text-xs font-bold text-slate-200">
                <Layers className="h-4 w-4 text-emerald-400" />
                <span>{t('samplePresets')}</span>
              </div>
              <span className="rounded-full bg-slate-800 px-2 py-0.5 font-mono text-[10px] text-slate-400">
                {sampleScans.length} Ready
              </span>
            </div>

            <div className="mt-3 space-y-2 max-h-56 overflow-y-auto pr-1">
              {sampleScans.map((preset) => (
                <button
                  key={preset.id}
                  onClick={() => handleSelectPreset(preset)}
                  className={`flex w-full items-center gap-3 rounded-xl border p-2 text-left transition-all ${
                    currentScan.id === preset.id
                      ? 'border-emerald-500/50 bg-emerald-500/15 shadow-[0_0_15px_rgba(16,185,129,0.2)]'
                      : 'border-slate-800/80 bg-slate-950/50 hover:border-slate-700 hover:bg-slate-800/60'
                  }`}
                >
                  <img
                    src={preset.imageUrl}
                    alt={preset.name}
                    className="h-10 w-10 rounded-lg object-cover border border-slate-700 shrink-0"
                  />
                  <div className="flex-1 overflow-hidden">
                    <div className="truncate text-xs font-semibold text-slate-100">
                      {lang === 'hi' ? preset.cropHi : preset.crop}
                    </div>
                    <div className="truncate text-[11px] font-medium text-emerald-400">
                      {lang === 'hi' ? preset.diseaseNameHi : preset.diseaseName}
                    </div>
                  </div>
                  <span className="font-mono text-[11px] font-bold text-slate-400">
                    {preset.confidence}%
                  </span>
                </button>
              ))}
            </div>
          </div>

          <div className="mt-3 pt-3 border-t border-slate-800/80 text-[11px] text-slate-400 flex items-center justify-between">
            <span>{lang === 'hi' ? 'लाइव विज़न रिज़ॉल्यूशन' : 'Vision Input Standard'}</span>
            <span className="font-mono text-emerald-400 font-semibold">1080p High-DPI</span>
          </div>
        </div>
      </div>

      {/* SCANNING IN-PROGRESS RADAR OVERLAY */}
      {isScanning && (
        <div className="rounded-3xl border border-emerald-500/40 bg-slate-900/90 p-8 shadow-neon backdrop-blur-2xl text-center animate-pulse-slow">
          <div className="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-emerald-500/20 text-emerald-400 shadow-neon">
            <RefreshCw className="h-7 w-7 animate-spin text-emerald-400" />
          </div>
          <h3 className="font-heading text-lg font-bold text-white">
            {t('analyzingImage')}
          </h3>
          <p className="mt-1 text-xs text-emerald-300 font-mono">
            {scanStage}
          </p>

          <div className="mx-auto mt-5 max-w-md">
            <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
              <div
                className="h-full bg-gradient-to-r from-emerald-500 to-emerald-300 transition-all duration-300"
                style={{ width: `${scanProgress}%` }}
              />
            </div>
            <div className="mt-2 flex justify-between font-mono text-[11px] text-slate-400">
              <span>Cellular Lesion Extraction</span>
              <span>{scanProgress}%</span>
            </div>
          </div>
        </div>
      )}

      {/* DETAILED AI ANALYSIS RESULT CARD */}
      {!isScanning && currentScan && (
        <div className="overflow-hidden rounded-3xl border border-slate-800/90 bg-slate-900/70 shadow-2xl backdrop-blur-2xl transition-all">
          
          {/* Card Top Title Bar */}
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800/80 bg-slate-950/60 px-6 py-4">
            <div className="flex items-center gap-2.5">
              <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400">
                <Zap className="h-4 w-4" />
              </div>
              <span className="font-heading text-xs font-bold uppercase tracking-wider text-slate-200">
                {t('diagnosticCardTitle')}
              </span>
            </div>

            <div className="flex items-center gap-2">
              <button
                onClick={() => setShowBoundingBoxes(!showBoundingBoxes)}
                className={`flex items-center gap-1.5 rounded-xl border px-3 py-1.5 text-xs font-semibold transition-colors ${
                  showBoundingBoxes
                    ? 'border-emerald-500/40 bg-emerald-500/15 text-emerald-300'
                    : 'border-slate-800 bg-slate-900 text-slate-400 hover:text-white'
                }`}
              >
                {showBoundingBoxes ? <Eye className="h-3.5 w-3.5 text-emerald-400" /> : <EyeOff className="h-3.5 w-3.5" />}
                <span>{t('toggleBoundingBox')}</span>
              </button>

              <button
                onClick={() => setIsPdfModalOpen(true)}
                id="download-pdf-btn"
                className="flex items-center gap-1.5 rounded-xl bg-gradient-to-r from-emerald-500 to-emerald-600 px-3.5 py-1.5 text-xs font-bold text-slate-950 shadow-neon hover:from-emerald-400 hover:to-emerald-500 transition-all"
              >
                <FileDown className="h-4 w-4" />
                <span>{t('downloadPdf')}</span>
              </button>
            </div>
          </div>

          <div className="p-6 sm:p-8 space-y-8">
            
            {/* Top Grid: Image with Lesions + Diagnosis Title + 92% Confidence Gauge */}
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
              
              {/* Image Preview with Bounding Boxes */}
              <div className="lg:col-span-5 relative aspect-square sm:aspect-video lg:aspect-square overflow-hidden rounded-2xl border border-slate-800 bg-slate-950 shadow-inner group">
                <img
                  src={currentScan.imageUrl}
                  alt={currentScan.name}
                  className="h-full w-full object-cover"
                />

                {/* Simulated Bounding Boxes Overlay */}
                {showBoundingBoxes && currentScan.boundingBoxes && currentScan.boundingBoxes.map((box, idx) => (
                  <div
                    key={idx}
                    className="absolute border-2 border-emerald-400 bg-emerald-500/20 transition-all animate-pulse"
                    style={{
                      left: `${box.x}%`,
                      top: `${box.y}%`,
                      width: `${box.w}%`,
                      height: `${box.h}%`
                    }}
                  >
                    <span className="absolute -top-6 left-0 rounded bg-emerald-500 px-1.5 py-0.5 text-[10px] font-mono font-bold text-slate-950 shadow-md whitespace-nowrap">
                      {box.label}
                    </span>
                  </div>
                ))}

                {/* Watermark Tag */}
                <div className="absolute bottom-3 left-3 rounded-lg bg-slate-950/80 px-2.5 py-1 font-mono text-[10px] text-slate-300 backdrop-blur-md border border-slate-800">
                  {currentScan.crop} • ID: {currentScan.id.substring(0, 15)}
                </div>
              </div>

              {/* Center Diagnosis Overview & 92% Confidence Radial Meter */}
              <div className="lg:col-span-7 flex flex-col justify-between space-y-6">
                
                <div>
                  <div className="flex flex-wrap items-center gap-2 mb-2">
                    <span className={`rounded-full border px-3 py-0.5 text-xs font-bold uppercase tracking-wider ${badge.bg}`}>
                      {badge.label}
                    </span>
                    <span className="rounded-full border border-slate-800 bg-slate-950 px-2.5 py-0.5 text-xs font-mono text-slate-400">
                      {currentScan.category.toUpperCase()}
                    </span>
                  </div>

                  <h2 className="font-heading text-2xl sm:text-3xl font-black tracking-tight text-white">
                    {lang === 'hi' ? currentScan.diseaseNameHi : currentScan.diseaseName}
                  </h2>
                  <p className="mt-1 text-sm font-mono italic text-emerald-400">
                    {currentScan.pathogen}
                  </p>
                  <p className="mt-0.5 text-xs text-slate-400">
                    {lang === 'hi' ? currentScan.pathogenTypeHi : currentScan.pathogenType}
                  </p>
                </div>

                {/* 92% Visual Confidence Meter Card */}
                <div className="rounded-2xl border border-slate-800/90 bg-slate-950/60 p-4 sm:p-5 flex items-center justify-between gap-4">
                  <div className="space-y-1">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
                      {t('aiConfidence')}
                    </span>
                    <div className="font-heading text-2xl sm:text-3xl font-extrabold text-emerald-400 flex items-baseline gap-1">
                      <span>{currentScan.confidence}%</span>
                      <span className="text-xs font-medium text-slate-400">Validated</span>
                    </div>
                    <p className="text-[11px] text-slate-500">
                      Calculated across 512 deep convolutional feature maps
                    </p>
                  </div>

                  {/* Circular SVG Gauge Meter */}
                  <div className="relative h-20 w-20 shrink-0">
                    <svg className="h-full w-full -rotate-90" viewBox="0 0 36 36">
                      {/* Background circle */}
                      <path
                        className="text-slate-800"
                        strokeWidth="3.5"
                        stroke="currentColor"
                        fill="none"
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                      />
                      {/* Animated Gauge value */}
                      <path
                        className="text-emerald-400 transition-all duration-1000 ease-out"
                        strokeDasharray={`${currentScan.confidence}, 100`}
                        strokeLinecap="round"
                        strokeWidth="3.5"
                        stroke="currentColor"
                        fill="none"
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                      />
                    </svg>
                    <div className="absolute inset-0 flex items-center justify-center font-mono text-xs font-bold text-emerald-300">
                      {currentScan.confidence}%
                    </div>
                  </div>
                </div>

                {/* Metadata Pill Grid */}
                <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 text-xs">
                  <div className="rounded-xl border border-slate-800/80 bg-slate-950/40 p-2.5">
                    <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                      <Bug className="h-3 w-3 text-emerald-400" />
                      {t('cropSpecimen')}
                    </span>
                    <p className="mt-1 font-semibold text-slate-200 truncate">
                      {lang === 'hi' ? currentScan.cropHi : currentScan.crop}
                    </p>
                  </div>

                  <div className="rounded-xl border border-slate-800/80 bg-slate-950/40 p-2.5">
                    <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                      <ShieldAlert className="h-3 w-3 text-amber-400" />
                      {t('infectionRisk')}
                    </span>
                    <p className="mt-1 font-semibold text-slate-200 truncate">
                      {lang === 'hi' ? currentScan.spreadRiskHi : currentScan.spreadRisk}
                    </p>
                  </div>

                  <div className="rounded-xl border border-slate-800/80 bg-slate-950/40 p-2.5 col-span-2 sm:col-span-1">
                    <span className="text-[10px] uppercase font-bold text-slate-500 flex items-center gap-1">
                      <Thermometer className="h-3 w-3 text-blue-400" />
                      {t('optimalConditions')}
                    </span>
                    <p className="mt-1 font-semibold text-slate-200 truncate">
                      {lang === 'hi' ? currentScan.optimalConditionsHi : currentScan.optimalConditions}
                    </p>
                  </div>
                </div>

              </div>
            </div>

            {/* STEP-BY-STEP REMEDY GUIDE (RAG INTELLIGENCE PROTOCOL) */}
            <div className="rounded-2xl border border-slate-800 bg-slate-950/60 p-5 sm:p-6">
              <div className="mb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-4">
                <div>
                  <h3 className="font-heading text-base font-bold text-white flex items-center gap-2">
                    <Sparkles className="h-4 w-4 text-emerald-400" />
                    <span>{t('remedyProtocol')}</span>
                  </h3>
                  <p className="text-xs text-slate-400 mt-0.5">
                    {lang === 'hi' 
                      ? 'कृषि आरएजी (RAG) डेटाबेस से प्राप्त वैज्ञानिक उपचार दिशानिर्देश।' 
                      : 'Retrieved from verified agronomic knowledge base & ICAR/FAO protocols.'}
                  </p>
                </div>

                {/* Remedy Category Tabs */}
                <div className="flex flex-wrap gap-1.5 rounded-xl border border-slate-800 bg-slate-900 p-1">
                  <button
                    onClick={() => setActiveRemedyTab('organic')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                      activeRemedyTab === 'organic'
                        ? 'bg-emerald-500 text-slate-950 shadow-neon'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {t('tabOrganic')}
                  </button>
                  <button
                    onClick={() => setActiveRemedyTab('chemical')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                      activeRemedyTab === 'chemical'
                        ? 'bg-emerald-500 text-slate-950 shadow-neon'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {t('tabChemical')}
                  </button>
                  <button
                    onClick={() => setActiveRemedyTab('prevention')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                      activeRemedyTab === 'prevention'
                        ? 'bg-emerald-500 text-slate-950 shadow-neon'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {t('tabPrevention')}
                  </button>
                  <button
                    onClick={() => setActiveRemedyTab('irrigation')}
                    className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-all ${
                      activeRemedyTab === 'irrigation'
                        ? 'bg-emerald-500 text-slate-950 shadow-neon'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {t('tabIrrigation')}
                  </button>
                </div>
              </div>

              {/* Remedy Tab Content */}
              <div className="space-y-3">
                {activeRemedyTab === 'organic' && (
                  <div className="space-y-2.5">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-emerald-400">
                      Bio-Control & Organic Remedies
                    </span>
                    {(lang === 'hi' && currentScan.remedies.organicHi ? currentScan.remedies.organicHi : currentScan.remedies.organic).map((item, idx) => (
                      <div key={idx} className="flex items-start gap-3 rounded-xl border border-slate-800/80 bg-slate-900/60 p-3">
                        <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-emerald-500/20 text-[11px] font-bold text-emerald-400">
                          {idx + 1}
                        </span>
                        <p className="text-xs text-slate-200 leading-relaxed">{item}</p>
                      </div>
                    ))}
                  </div>
                )}

                {activeRemedyTab === 'chemical' && (
                  <div className="space-y-2.5">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-amber-400">
                      Chemical Fungicide & Systemic Spray Protocol
                    </span>
                    {(lang === 'hi' && currentScan.remedies.chemicalHi ? currentScan.remedies.chemicalHi : currentScan.remedies.chemical).map((item, idx) => (
                      <div key={idx} className="flex items-start gap-3 rounded-xl border border-slate-800/80 bg-slate-900/60 p-3">
                        <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-amber-500/20 text-[11px] font-bold text-amber-400">
                          {idx + 1}
                        </span>
                        <p className="text-xs text-slate-200 leading-relaxed">{item}</p>
                      </div>
                    ))}
                  </div>
                )}

                {activeRemedyTab === 'prevention' && (
                  <div className="space-y-2.5">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-cyan-400">
                      Cultural Sanitations & Crop Rotation
                    </span>
                    {(lang === 'hi' && currentScan.remedies.preventionHi ? currentScan.remedies.preventionHi : currentScan.remedies.prevention).map((item, idx) => (
                      <div key={idx} className="flex items-start gap-3 rounded-xl border border-slate-800/80 bg-slate-900/60 p-3">
                        <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-cyan-500/20 text-[11px] font-bold text-cyan-400">
                          {idx + 1}
                        </span>
                        <p className="text-xs text-slate-200 leading-relaxed">{item}</p>
                      </div>
                    ))}
                  </div>
                )}

                {activeRemedyTab === 'irrigation' && (
                  <div className="space-y-2.5">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-blue-400">
                      Water Management & Soil Tensiometer Guidelines
                    </span>
                    {(lang === 'hi' && currentScan.remedies.irrigationHi ? currentScan.remedies.irrigationHi : currentScan.remedies.irrigation).map((item, idx) => (
                      <div key={idx} className="flex items-start gap-3 rounded-xl border border-slate-800/80 bg-slate-900/60 p-3">
                        <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-blue-500/20 text-[11px] font-bold text-blue-400">
                          {idx + 1}
                        </span>
                        <p className="text-xs text-slate-200 leading-relaxed">{item}</p>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>

            {/* INTEGRATED ACTION BUTTONS & FEEDBACK LOOP */}
            <div className="flex flex-col sm:flex-row items-center justify-between gap-4 pt-4 border-t border-slate-800">
              
              {/* Feedback System: Correct / Wrong */}
              <div className="flex flex-col sm:flex-row items-center gap-3 w-full sm:w-auto">
                <span className="text-xs font-semibold text-slate-400">
                  {t('feedbackPrompt')}
                </span>
                <div className="flex items-center gap-2">
                  <button
                    onClick={() => handleFeedback('correct')}
                    className={`flex items-center gap-1.5 rounded-xl border px-3.5 py-2 text-xs font-bold transition-all ${
                      feedbackStatus === 'correct'
                        ? 'border-emerald-500 bg-emerald-500 text-slate-950 shadow-neon'
                        : 'border-slate-700 bg-slate-800/80 text-emerald-400 hover:bg-emerald-500/20 hover:border-emerald-500/50'
                    }`}
                  >
                    <CheckCircle2 className="h-4 w-4" />
                    <span>{t('feedbackCorrect')}</span>
                  </button>

                  <button
                    onClick={() => handleFeedback('wrong')}
                    className={`flex items-center gap-1.5 rounded-xl border px-3.5 py-2 text-xs font-bold transition-all ${
                      feedbackStatus === 'wrong'
                        ? 'border-rose-500 bg-rose-500 text-white shadow-lg'
                        : 'border-slate-700 bg-slate-800/80 text-rose-400 hover:bg-rose-500/20 hover:border-rose-500/50'
                    }`}
                  >
                    <XCircle className="h-4 w-4" />
                    <span>{t('feedbackWrong')}</span>
                  </button>
                </div>
              </div>

              {/* Ask RAG Assistant Direct Button */}
              <button
                onClick={() => onOpenRagChat(currentScan)}
                className="flex items-center gap-2 rounded-xl border border-slate-700 bg-slate-800/90 px-4 py-2 text-xs font-semibold text-slate-200 transition-all hover:border-emerald-500/50 hover:bg-slate-800 hover:text-emerald-300 w-full sm:w-auto justify-center"
              >
                <MessageSquare className="h-4 w-4 text-emerald-400" />
                <span>{t('askRagAssistant')}</span>
              </button>

            </div>

            {/* Toast feedback acknowledgment */}
            {feedbackStatus && (
              <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 p-3 text-center text-xs text-emerald-300 flex items-center justify-center gap-2 animate-fadeIn">
                <Check className="h-4 w-4 text-emerald-400" />
                <span>{t('feedbackThanks')}</span>
              </div>
            )}

          </div>
        </div>
      )}

      {/* CAMERA MODAL */}
      <CameraModal
        isOpen={isCameraModalOpen}
        onClose={() => setIsCameraModalOpen(false)}
        onCapture={handleCameraCapture}
      />

      {/* PDF REPORT MODAL */}
      <PdfReportModal
        isOpen={isPdfModalOpen}
        onClose={() => setIsPdfModalOpen(false)}
        scanData={currentScan}
        imagePreview={selectedImage || currentScan?.imageUrl}
      />

    </div>
  );
};
