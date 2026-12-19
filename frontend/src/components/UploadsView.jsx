import React from 'react';
import { Folder, UploadCloud, Calendar, CheckCircle2, AlertTriangle, ArrowRight } from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const UploadsView = ({ onNavigate }) => {
  const { lang } = useLanguage();

  const uploads = [
    {
      id: 'up-1',
      name: 'tomato_diseased.jpg',
      crop: 'Tomato',
      date: 'Today, 10:24 AM',
      status: 'Early Blight Detected',
      severity: 'Moderate',
      confidence: '92%',
      image: 'https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=300&q=80'
    },
    {
      id: 'up-2',
      name: 'apple_orchard_leaf.jpg',
      crop: 'Apple',
      date: 'Yesterday, 4:15 PM',
      status: 'Apple Scab',
      severity: 'Moderate',
      confidence: '94%',
      image: 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=300&q=80'
    },
    {
      id: 'up-3',
      name: 'potato_crop_field.jpg',
      crop: 'Potato',
      date: 'Sep 06, 2026',
      status: 'Late Blight',
      severity: 'High',
      confidence: '96%',
      image: 'https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=300&q=80'
    }
  ];

  return (
    <div className="space-y-6 pb-12">
      <div className="border-b border-gray-200 pb-5">
        <h1 className="font-heading text-2xl sm:text-3xl font-black text-slate-900 flex items-center gap-3">
          <Folder className="h-7 w-7 text-emerald-600" />
          <span>{lang === 'hi' ? 'मेरे अपलोड किए गए नमूने' : 'My Uploads'}</span>
        </h1>
        <p className="mt-1 text-xs sm:text-sm text-slate-600">
          History of all farm images and field diagnostic scans uploaded by Manoj Kumar.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        {uploads.map((up) => (
          <div
            key={up.id}
            className="rounded-2xl border border-gray-200 bg-white p-4 shadow-sm hover:border-emerald-300 hover:shadow-md transition-all space-y-3"
          >
            <img src={up.image} alt={up.name} className="h-44 w-full rounded-xl object-cover border border-gray-200" />
            <div>
              <div className="flex items-center justify-between">
                <span className="font-bold text-slate-900 text-sm">{up.name}</span>
                <span className="font-mono text-emerald-600 text-xs font-semibold">{up.confidence}</span>
              </div>
              <div className="text-xs text-rose-600 font-semibold mt-1">{up.status}</div>
              <div className="text-[11px] text-slate-500 mt-0.5 flex items-center gap-1">
                <Calendar className="h-3 w-3" />
                <span>{up.date}</span>
              </div>
            </div>

            <button
              onClick={() => onNavigate('detection')}
              className="w-full flex items-center justify-center gap-1.5 rounded-xl border border-gray-200 bg-gray-50 py-2 text-xs font-semibold text-slate-700 hover:text-emerald-700 hover:border-emerald-300 hover:bg-emerald-50/50 transition-all"
            >
              <span>View Analysis</span>
              <ArrowRight className="h-3.5 w-3.5" />
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};