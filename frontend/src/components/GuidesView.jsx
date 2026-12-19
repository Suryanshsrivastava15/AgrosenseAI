import React, { useState } from 'react';
import { 
  BookOpen, 
  Calendar, 
  ShieldCheck, 
  AlertCircle, 
  Droplets, 
  Sparkles, 
  Check, 
  Clock, 
  ArrowRight
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const GuidesView = ({ onOpenRagWithQuery }) => {
  const { lang, t } = useLanguage();

  const [activeGuideTab, setActiveGuideTab] = useState('spray'); // 'spray' | 'ipm' | 'frac'

  const sprayTimeline = [
    {
      stage: 'Pre-Planting / Seed Treatment',
      stageHi: 'बुवाई से पहले बीज उपचार',
      timing: 'Day 0',
      action: 'Soak seeds in 50°C warm water for 25 mins or treat with Trichoderma viride @ 10g/kg seed.',
      actionHi: 'बीजों को 50°C गर्म पानी में 25 मिनट रखें या ट्राइकोडर्मा विरिडी (10 ग्राम/किग्रा) से उपचारित करें।',
      type: 'Organic Prevention'
    },
    {
      stage: 'Vegetative Canopy Expansion',
      stageHi: 'वानस्पतिक वृद्धि एवं नई पत्तियां',
      timing: 'Day 20 - 30',
      action: 'Apply preventative Copper Hydroxide (2.0g/L) or Bacillus subtilis foliar spray before rainy period.',
      actionHi: 'बारिश से पहले कॉपर हाइड्रोक्साइड (2 ग्राम/लीटर) या बैसिलस सबटिलिस का छिड़काव करें।',
      type: 'Fungicidal Barrier'
    },
    {
      stage: 'Flowering & Budding',
      stageHi: 'फूल व कलियां आने की अवस्था',
      timing: 'Day 40 - 55',
      action: 'Avoid harsh synthetic copper. Deploy bio-fungicides and potassium phosphite to stimulate SAR resistance.',
      actionHi: 'तेज रासायनिक कवकनाशी से बचें। जैविक मित्र कवक और पोटैशियम फास्फाइट का छिड़काव करें।',
      type: 'Bio-Stimulant'
    },
    {
      stage: 'Fruit Set & Sizing',
      stageHi: 'फल बनने और बढ़ने की अवस्था',
      timing: 'Day 60 - 75',
      action: 'Systemic curative rotation (Azoxystrobin + Difenoconazole @ 1ml/L) if disease lesions appear.',
      actionHi: 'रोग के लक्षण दिखने पर एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का प्रणालीगत छिड़काव।',
      type: 'Curative Strike'
    }
  ];

  const fracRules = [
    {
      code: 'FRAC Group 11 (QoI)',
      examples: 'Azoxystrobin, Pyraclostrobin, Kresoxim-methyl',
      rule: 'High risk of fungal resistance. Never apply more than two consecutive applications per crop season.'
    },
    {
      code: 'FRAC Group 3 (DMI)',
      examples: 'Difenoconazole, Tebuconazole, Propiconazole',
      rule: 'Medium risk. Always rotate with multi-site contact protectants like Mancozeb or Chlorothalonil.'
    },
    {
      code: 'FRAC Group M03 & M01 (Multi-Site)',
      examples: 'Mancozeb, Copper Oxychloride, Sulfur',
      rule: 'Low risk of resistance. Excellent tank-mix partners to shield single-site systemic fungicides.'
    }
  ];

  return (
    <div className="space-y-8 pb-12">
      
      {/* Header */}
      <div className="border-b border-gray-200 pb-5">
        <h1 className="font-heading text-2xl sm:text-3xl font-black text-slate-900">
          {t('navGuides')}
        </h1>
        <p className="mt-1 text-xs sm:text-sm text-slate-600">
          {lang === 'hi' 
            ? 'वैज्ञानिक छिड़काव सारणी, कवकनाशी प्रतिरोध प्रबंधन (FRAC) और एकीकृत कीट प्रबंधन (IPM)।' 
            : 'Clinical agronomic treatment schedules, FRAC resistance stewardship, and Integrated Pest Management.'}
        </p>
      </div>

      {/* Guide Tabs */}
      <div className="flex rounded-xl border border-gray-200 bg-white p-1 w-fit shadow-sm">
        <button
          onClick={() => setActiveGuideTab('spray')}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeGuideTab === 'spray'
              ? 'bg-emerald-600 text-white shadow-sm'
              : 'text-slate-600 hover:text-emerald-700'
          }`}
        >
          {lang === 'hi' ? 'छिड़काव कैलेंडर' : 'Spray Calendar Protocol'}
        </button>
        <button
          onClick={() => setActiveGuideTab('frac')}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeGuideTab === 'frac'
              ? 'bg-emerald-600 text-white shadow-sm'
              : 'text-slate-600 hover:text-emerald-700'
          }`}
        >
          {lang === 'hi' ? 'FRAC प्रतिरोध नियम' : 'FRAC Resistance Codes'}
        </button>
      </div>

      {/* TAB: Spray Calendar Protocol */}
      {activeGuideTab === 'spray' && (
        <div className="space-y-4">
          <div className="rounded-3xl border border-gray-200 bg-white p-6 shadow-sm">
            <h3 className="font-heading text-base font-bold text-slate-900 mb-6 flex items-center gap-2">
              <Calendar className="h-4 w-4 text-emerald-600" />
              <span>{lang === 'hi' ? 'फसल चक्र अनुसार अनुशंसित छिड़काव सारणी' : 'Growth Stage Agronomic Spray Progression'}</span>
            </h3>

            <div className="space-y-6">
              {sprayTimeline.map((item, idx) => (
                <div key={idx} className="relative flex items-start gap-4 pl-2 group">
                  {/* Timeline connector line */}
                  {idx !== sprayTimeline.length - 1 && (
                    <div className="absolute left-6 top-8 bottom-0 w-0.5 bg-gray-200 -mb-6" />
                  )}

                  {/* Bullet badge */}
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-emerald-50 text-emerald-600 border border-emerald-200 z-10 shadow-sm">
                    <span className="font-mono text-xs font-bold">{idx + 1}</span>
                  </div>

                  <div className="flex-1 rounded-2xl border border-gray-200 bg-gray-50/60 p-4 transition-all group-hover:border-emerald-300">
                    <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1 mb-1.5">
                      <h4 className="font-heading text-sm font-bold text-slate-900">
                        {lang === 'hi' ? item.stageHi : item.stage}
                      </h4>
                      <div className="flex items-center gap-2">
                        <span className="rounded bg-gray-200 px-2 py-0.5 font-mono text-[10px] text-slate-600">
                          {item.timing}
                        </span>
                        <span className="rounded-full bg-emerald-100 border border-emerald-200 px-2 py-0.5 text-[10px] font-semibold text-emerald-800">
                          {item.type}
                        </span>
                      </div>
                    </div>
                    <p className="text-xs text-slate-600 leading-relaxed">
                      {lang === 'hi' ? item.actionHi : item.action}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB: FRAC Resistance Stewardship */}
      {activeGuideTab === 'frac' && (
        <div className="space-y-4">
          <div className="rounded-3xl border border-gray-200 bg-white p-6 shadow-sm space-y-4">
            <h3 className="font-heading text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
              <ShieldCheck className="h-4 w-4 text-emerald-600" />
              <span>{lang === 'hi' ? 'कवकनाशी प्रतिरोध प्रबंधन (FRAC दिशानिर्देश)' : 'FRAC (Fungicide Resistance Action Committee) Rules'}</span>
            </h3>
            <p className="text-xs text-slate-600 leading-relaxed mb-4">
              Repeated use of single-site mode of action fungicides breeds resistant pathogen mutations. Always integrate these FRAC codes:
            </p>

            <div className="space-y-3">
              {fracRules.map((rule, idx) => (
                <div
                  key={idx}
                  className="rounded-2xl border border-gray-200 bg-gray-50/60 p-4 space-y-2"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-mono text-xs font-bold text-emerald-600">
                      {rule.code}
                    </span>
                    <span className="text-[10px] text-slate-500">Active Mode of Action</span>
                  </div>
                  <p className="text-xs font-medium text-slate-900">
                    Active Ingredients: <span className="text-slate-600">{rule.examples}</span>
                  </p>
                  <p className="text-xs text-slate-600 leading-relaxed border-t border-gray-200 pt-2">
                    {rule.rule}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Direct RAG Assistant Banner */}
      <div className="rounded-3xl border border-emerald-200 bg-emerald-50/60 p-6 flex flex-col sm:flex-row items-center justify-between gap-4 shadow-sm">
        <div className="space-y-1 text-center sm:text-left">
          <h4 className="font-heading text-sm font-bold text-slate-900 flex items-center justify-center sm:justify-start gap-2">
            <Sparkles className="h-4 w-4 text-emerald-600" />
            <span>{lang === 'hi' ? 'कवकनाशी मात्रा गणना में सहायता चाहिए?' : 'Need tailored dosage calculations for your acreage?'}</span>
          </h4>
          <p className="text-xs text-slate-600">
            Consult the AgroSense RAG Assistant for exact tank-mix volumes and pre-harvest intervals.
          </p>
        </div>
        <button
          onClick={() => onOpenRagWithQuery('Calculate tank mix dosage for 5 acres of Tomato with Early Blight.')}
          className="rounded-xl bg-emerald-600 px-4 py-2 text-xs font-bold text-white shadow-sm hover:bg-emerald-700 transition-all shrink-0"
        >
          {lang === 'hi' ? 'RAG सहायक से पूछें' : 'Calculate with RAG'}
        </button>
      </div>

    </div>
  );
};