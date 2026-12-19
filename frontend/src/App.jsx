import React, { useState } from 'react';
import { LanguageProvider, useLanguage } from './context/LanguageContext';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';
import { HomeView } from './components/HomeView';
import { DiseaseDetectionView } from './components/DiseaseDetectionView';
import { FruitsCatalogView } from './components/FruitsCatalogView';
import { VegetablesCatalogView } from './components/VegetablesCatalogView';
import { EncyclopediaView } from './components/EncyclopediaView';
import { AnalyticsView } from './components/AnalyticsView';
import { UploadsView } from './components/UploadsView';
import { GuidesView } from './components/GuidesView';
import { VisualDatabaseView } from './components/VisualDatabaseView';
import { AuthModal } from './components/AuthModal';
import { CameraModal } from './components/CameraModal';
import { RAGChatDrawer } from './components/RAGChatDrawer';
import { Bot } from 'lucide-react';

function AgroSenseApp() {
  const { lang } = useLanguage();
  
  const [currentScreen, setCurrentScreen] = useState('home'); 
  const [isMobileSidebarOpen, setIsMobileSidebarOpen] = useState(false);
  
  // Lifted state so App knows when sidebar expands/collapses
  const [isSidebarExpanded, setIsSidebarExpanded] = useState(false);

  const [uploadedFile, setUploadedFile] = useState(null);
  const [uploadedPreviewUrl, setUploadedPreviewUrl] = useState(null);

  const [isCameraModalOpen, setIsCameraModalOpen] = useState(false);
  const [isRagDrawerOpen, setIsRagDrawerOpen] = useState(false);
  const [ragInitialQuery, setRagInitialQuery] = useState('');

  const handleNavigate = (screenId) => {
    setCurrentScreen(screenId);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleUploadImage = (file) => {
    if (file) {
      setUploadedFile(file);
      try {
        const previewUrl = URL.createObjectURL(file);
        setUploadedPreviewUrl(previewUrl);
      } catch {
        setUploadedPreviewUrl(null);
      }
    }
    setCurrentScreen('detection');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleCameraCapture = async (capturedData) => {
    if (capturedData?.imageUrl) {
      setUploadedPreviewUrl(capturedData.imageUrl);
      if (capturedData.imageUrl.startsWith('data:')) {
        try {
          const res = await fetch(capturedData.imageUrl);
          const blob = await res.blob();
          const file = new File([blob], 'camera_capture.jpg', { type: 'image/jpeg' });
          setUploadedFile(file);
        } catch {
          setUploadedFile(null);
        }
      }
    }
    setCurrentScreen('detection');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleSelectSpecimenForScan = async (specimen) => {
    if (specimen && specimen.imageUrl) {
      setUploadedPreviewUrl(specimen.imageUrl);
      try {
        const res = await fetch(specimen.imageUrl);
        const blob = await res.blob();
        const filename = `${specimen.id || 'specimen'}.jpg`;
        const file = new File([blob], filename, { type: blob.type || 'image/jpeg' });
        setUploadedFile(file);
      } catch {
        setUploadedFile(null);
      }
    }
    setCurrentScreen('detection');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleOpenRagChat = (scanOrQuery) => {
    if (typeof scanOrQuery === 'string') {
      setRagInitialQuery(scanOrQuery);
    } else if (scanOrQuery && scanOrQuery.diseaseName) {
      setRagInitialQuery(`How to effectively treat and prevent ${scanOrQuery.diseaseName} on ${scanOrQuery.crop}?`);
    } else {
      setRagInitialQuery('');
    }
    setIsRagDrawerOpen(true);
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 flex flex-col antialiased selection:bg-emerald-500/30 selection:text-emerald-900">
      
      <Navbar
        currentScreen={currentScreen}
        onNavigate={handleNavigate}
        onToggleMobileSidebar={() => setIsMobileSidebarOpen(!isMobileSidebarOpen)}
      />

      <div className="flex flex-1">
        <Sidebar
          currentScreen={currentScreen}
          onNavigate={handleNavigate}
          isMobileOpen={isMobileSidebarOpen}
          onCloseMobile={() => setIsMobileSidebarOpen(false)}
          isExpanded={isSidebarExpanded}
          setIsExpanded={setIsSidebarExpanded}
        />

        {/* Dynamic Padding: Shifts content smoothly based on sidebar state */}
        <main className={`flex-1 transition-all duration-300 ${isSidebarExpanded ? 'lg:pl-60' : 'lg:pl-20'}`}>
          <div className="mx-auto max-w-[1700px] px-4 py-6 sm:px-6 sm:py-8 lg:px-8">
            
            {currentScreen === 'home' && (
              <HomeView
                onNavigate={handleNavigate}
                onUploadImage={handleUploadImage}
                onStartCamera={() => setIsCameraModalOpen(true)}
              />
            )}

            {currentScreen === 'detection' && (
              <DiseaseDetectionView
                uploadedFile={uploadedFile}
                uploadedPreviewUrl={uploadedPreviewUrl}
                onUploadNewFile={handleUploadImage}
                onOpenRagChat={handleOpenRagChat}
                onStartCamera={() => setIsCameraModalOpen(true)}
                onReplaceImage={() => handleNavigate('home')}
              />
            )}

            {currentScreen === 'database' && (
              <VisualDatabaseView
                initialCategory="all"
                onSelectSpecimenForScan={handleSelectSpecimenForScan}
                onOpenRagWithQuery={handleOpenRagChat}
                onNavigate={handleNavigate}
              />
            )}

            {currentScreen === 'fruits' && (
              <VisualDatabaseView
                initialCategory="fruits"
                onSelectSpecimenForScan={handleSelectSpecimenForScan}
                onOpenRagWithQuery={handleOpenRagChat}
                onNavigate={handleNavigate}
              />
            )}

            {currentScreen === 'vegetables' && (
              <VisualDatabaseView
                initialCategory="vegetables"
                onSelectSpecimenForScan={handleSelectSpecimenForScan}
                onOpenRagWithQuery={handleOpenRagChat}
                onNavigate={handleNavigate}
              />
            )}

            {currentScreen === 'leaves' && (
              <VisualDatabaseView
                initialCategory="leaves"
                onSelectSpecimenForScan={handleSelectSpecimenForScan}
                onOpenRagWithQuery={handleOpenRagChat}
                onNavigate={handleNavigate}
              />
            )}

            {currentScreen === 'crops' && (
              <VisualDatabaseView
                initialCategory="leaves"
                onSelectSpecimenForScan={handleSelectSpecimenForScan}
                onOpenRagWithQuery={handleOpenRagChat}
                onNavigate={handleNavigate}
              />
            )}

            {currentScreen === 'analytics' && <AnalyticsView />}
            {currentScreen === 'uploads' && <UploadsView onNavigate={handleNavigate} />}
            {(currentScreen === 'guides' || currentScreen === 'help' || currentScreen === 'settings') && (
              <GuidesView onOpenRagWithQuery={handleOpenRagChat} />
            )}

          </div>
        </main>
      </div>

      <div className="fixed bottom-6 right-6 z-30">
        <button
          onClick={() => handleOpenRagChat('')}
          className="group relative flex items-center gap-2.5 rounded-full border border-emerald-500/40 bg-white/95 py-2.5 px-4 text-xs font-bold text-slate-800 shadow-[0_0_25px_rgba(16,185,129,0.35)] backdrop-blur-xl transition-all duration-300 hover:scale-105 hover:border-emerald-500 hover:bg-slate-50 focus:outline-none"
        >
          <div className="flex h-7 w-7 items-center justify-center rounded-full bg-emerald-500 text-white shadow-neon">
            <Bot className="h-4 w-4" />
          </div>
          <span className="hidden sm:inline">
            {lang === 'hi' ? 'आरएजी कृषि सहायक' : 'Ask AgriLens RAG'}
          </span>
        </button>
      </div>

      <AuthModal />
      <CameraModal 
        isOpen={isCameraModalOpen} 
        onClose={() => setIsCameraModalOpen(false)} 
        onCapture={handleCameraCapture} 
      />
      <RAGChatDrawer isOpen={isRagDrawerOpen} onClose={() => setIsRagDrawerOpen(false)} initialQuery={ragInitialQuery} />

    </div>
  );
}

export default function App() {
  return (
    <LanguageProvider>
      <AuthProvider>
        <AgroSenseApp />
      </AuthProvider>
    </LanguageProvider>
  );
}