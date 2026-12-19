import React, { useState } from 'react';
import { 
  Home, 
  Apple, 
  Carrot, 
  Wheat, 
  Leaf, 
  Microscope, 
  BarChart2, 
  Folder, 
  BookOpen, 
  Settings, 
  HelpCircle,
  Sprout,
  Database,
  X,
  ChevronRight,
  ChevronLeft
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';

export const Sidebar = ({ 
  currentScreen, 
  onNavigate, 
  isMobileOpen, 
  onCloseMobile 
}) => {
  const { lang } = useLanguage();
  
  // State for collapsible desktop sidebar (false = icon-only, true = fully expanded)
  const [isExpanded, setIsExpanded] = useState(false);

  const primaryNav = [
    { id: 'home', label: lang === 'hi' ? 'होम' : 'Home', icon: Home },
    { id: 'database', label: lang === 'hi' ? 'रोग डेटाबेस' : 'Visual DB', icon: Database },
    { id: 'fruits', label: lang === 'hi' ? 'फल' : 'Fruits', icon: Apple },
    { id: 'vegetables', label: lang === 'hi' ? 'सब्जियां' : 'Vegetables', icon: Carrot },
    { id: 'crops', label: lang === 'hi' ? 'फसलें' : 'Crops', icon: Wheat },
    { id: 'leaves', label: lang === 'hi' ? 'पत्तियां' : 'Leaves', icon: Leaf },
  ];

  const secondaryNav = [
    { id: 'detection', label: lang === 'hi' ? 'रोग पहचान' : 'Disease Detection', icon: Microscope },
    { id: 'analytics', label: lang === 'hi' ? 'विश्लेषण' : 'Analytics', icon: BarChart2 },
    { id: 'uploads', label: lang === 'hi' ? 'मेरे अपलोड' : 'My Uploads', icon: Folder },
    { id: 'guides', label: lang === 'hi' ? 'गाइड व सुझाव' : 'Guides & Tips', icon: BookOpen },
  ];

  const tertiaryNav = [
    { id: 'settings', label: lang === 'hi' ? 'सेटिंग्स' : 'Settings', icon: Settings },
    { id: 'help', label: lang === 'hi' ? 'सहायता' : 'Help & Support', icon: HelpCircle },
  ];

  const getBannerText = () => {
    switch (currentScreen) {
      case 'database':
        return { title: lang === 'hi' ? 'प्रमाणित पादप रोग डेटाबेस' : 'Visual Botanical Pathology DB', sub: lang === 'hi' ? 'ICAR व FAO प्रमाणित उपचार' : 'ICAR & FAO Certified Protocols' };
      case 'fruits':
        return { title: lang === 'hi' ? 'स्वस्थ आहार बेहतर कल' : 'Healthy Food Brighter Tomorrows', sub: null };
      case 'crops':
        return { title: lang === 'hi' ? 'स्वस्थ खेत बेहतर कल' : 'Healthy Fields Brighter Tomorrows', sub: lang === 'hi' ? '"पीढ़ियों के लिए टिकाऊ खेती"' : '"Sustainable Farming for Generations"' };
      case 'vegetables':
        return { title: lang === 'hi' ? 'स्वस्थ सब्जियां मजबूत समाज' : 'Healthy Vegetables Stronger Communities', sub: null };
      default:
        return { title: lang === 'hi' ? 'स्वस्थ खेत बेहतर कल' : 'Healthy Farms Brighter Tomorrows', sub: null };
    }
  };

  const banner = getBannerText();

  const handleItemClick = (screenId) => {
    onNavigate(screenId);
    if (onCloseMobile) {
      onCloseMobile();
    }
  };

  const renderNavGroup = (items) => (
    <div className="space-y-1">
      {items.map((item) => {
        const Icon = item.icon;
        const isActive = currentScreen === item.id;
        return (
          <button
            key={item.id}
            onClick={() => handleItemClick(item.id)}
            title={!isExpanded ? item.label : ""}
            className={`group flex items-center transition-all ${
              isExpanded ? 'w-full px-3.5 py-2.5 gap-3.5 rounded-xl' : 'w-10 h-10 mx-auto justify-center rounded-xl'
            } ${
              isActive
                ? 'bg-emerald-50 text-emerald-600 border border-emerald-200 shadow-sm font-semibold'
                : 'text-slate-600 hover:bg-gray-100 hover:text-emerald-600'
            }`}
          >
            <Icon className={`h-4 w-4 shrink-0 transition-colors ${isActive ? 'text-emerald-600' : 'text-slate-400 group-hover:text-emerald-500'}`} />
            {isExpanded && <span className="text-xs whitespace-nowrap overflow-hidden text-ellipsis">{item.label}</span>}
          </button>
        );
      })}
    </div>
  );

  return (
    <>
      {/* Mobile Backdrop */}
      {isMobileOpen && (
        <div
          onClick={onCloseMobile}
          className="fixed inset-0 z-40 bg-slate-900/50 backdrop-blur-sm lg:hidden"
        />
      )}

      {/* Fixed Sidebar - Clean White Light Theme */}
      <aside
        className={`fixed top-16 bottom-0 left-0 z-40 flex flex-col justify-between border-r border-gray-200 bg-white transition-all duration-300 ease-in-out lg:translate-x-0 ${
          isMobileOpen ? 'translate-x-0 shadow-2xl w-60' : '-translate-x-full lg:translate-x-0'
        } ${isExpanded ? 'lg:w-60 lg:shadow-xl' : 'lg:w-20'}`}
      >
        <div className="flex-1 overflow-y-auto px-3 py-4 space-y-4 overflow-x-hidden">
          
          {/* Header controls inside sidebar */}
          <div className={`flex items-center pb-2 border-b border-gray-100 ${isExpanded ? 'justify-between' : 'justify-center'}`}>
            {isExpanded && <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider px-2 hidden lg:block">Menu</span>}
            
            {/* Collapse/Expand Toggle Button */}
            <button 
              onClick={() => setIsExpanded(!isExpanded)} 
              className="hidden lg:flex p-1.5 rounded-lg bg-gray-50 text-slate-500 hover:text-emerald-600 hover:bg-emerald-50 transition-colors"
              title={isExpanded ? "Collapse Sidebar" : "Expand Sidebar"}
            >
              {isExpanded ? <ChevronLeft className="h-4 w-4" /> : <ChevronRight className="h-4 w-4" />}
            </button>

            {/* Mobile Close Icon */}
            <button onClick={onCloseMobile} className="lg:hidden p-1 text-slate-400 hover:text-emerald-600 ml-auto">
              <X className="h-5 w-5" />
            </button>
          </div>

          {renderNavGroup(primaryNav)}
          <div className="h-px bg-gray-100" />
          {renderNavGroup(secondaryNav)}
          <div className="h-px bg-gray-100" />
          {renderNavGroup(tertiaryNav)}

        </div>

        {/* Bottom Banner Card (Visible only when sidebar is expanded) */}
        {isExpanded && (
          <div className="p-3 hidden lg:block">
            <div className="relative overflow-hidden rounded-2xl border border-gray-200 bg-gray-50 p-4 shadow-sm">
              <div className="relative z-10 space-y-2">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-100 text-emerald-600 border border-emerald-200">
                  <Sprout className="h-4 w-4" />
                </div>
                <h4 className="font-heading text-xs font-bold leading-snug text-slate-800">
                  {banner.title}
                </h4>
                {banner.sub && (
                  <p className="text-[10px] italic text-slate-500 leading-tight">
                    {banner.sub}
                  </p>
                )}
                <div className="h-0.5 w-10 rounded-full bg-emerald-500 mt-1" />
              </div>
            </div>
          </div>
        )}

      </aside>
    </>
  );
};