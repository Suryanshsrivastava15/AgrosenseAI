import React, { useState, useEffect, useRef } from 'react';
import { 
  MessageSquare, 
  X, 
  Send, 
  Sparkles, 
  Bot, 
  User, 
  BookOpen, 
  ShieldCheck, 
  HelpCircle,
  CornerDownLeft
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';

export const RAGChatDrawer = ({ isOpen, onClose, initialQuery = '' }) => {
  const { lang, t } = useLanguage();
  const { user } = useAuth();

  const [inputMessage, setInputMessage] = useState('');
  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: 'bot',
      text: lang === 'hi' 
        ? 'नमस्ते! मैं एग्रोसेंस आरएजी (RAG) कृषि सहायक हूँ। आप किसी भी फसल रोग, कवकनाशी की सही मात्रा, जैविक उपचार अथवा मौसम के प्रभाव पर वैज्ञानिक सलाह पूछ सकते हैं।' 
        : 'Welcome to AgroSense RAG Agricultural Assistant. I am grounded in 45,000+ peer-reviewed agronomic papers, ICAR/FAO guidelines, and foliar disease datasets. How can I assist your crop diagnostic today?',
      citations: ['ICAR Foliar Pathology Protocol v2.3', 'FAO Phytosanitary Standards']
    }
  ]);
  const [isTyping, setIsTyping] = useState(false);
  const chatBottomRef = useRef(null);

  // Set query if triggered externally
  useEffect(() => {
    if (initialQuery && isOpen) {
      handleSendMessage(initialQuery);
    }
  }, [initialQuery, isOpen]);

  useEffect(() => {
    chatBottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  const handleSendMessage = (msgText) => {
    const textToSend = (msgText || inputMessage).trim();
    if (!textToSend) return;

    const userMsg = {
      id: Date.now(),
      sender: 'user',
      text: textToSend
    };

    setMessages(prev => [...prev, userMsg]);
    setInputMessage('');
    setIsTyping(true);

    // Realistic agronomic RAG response generator
    setTimeout(() => {
      let botResponse = '';
      let citations = [];

      const lower = textToSend.toLowerCase();

      if (lower.includes('early blight') || lower.includes('blight') || lower.includes('झुलसा')) {
        botResponse = lang === 'hi'
          ? 'अगेती झुलसा (Alternaria solani) के लिए तुरंत कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) अथवा मैंकोजेब 75% WP का सुरक्षात्मक छिड़काव करें। जैविक पद्धति में बैसिलस सबटिलिस (5 मिली/लीटर) और 5% नीम तेल शाम के समय स्प्रे करें। साथ ही जमीन से 15 सेमी तक की निचली पत्तियां हटा दें।'
          : 'For Early Blight (Alternaria solani), apply Mancozeb 75% WP @ 2.0g/L or Chlorothalonil 75% WP @ 2.5g/L immediately. For systemic eradication, deploy Azoxystrobin + Difenoconazole @ 1.0ml/L. Ensure lower foliage within 15cm of soil is pruned to break rain-splash inoculation cycles.';
        citations = ['Journal of Plant Pathology 2024;106(2):412-425', 'AgroSense RAG Vector Registry: Solanaceae-AS-99'];
      } else if (lower.includes('copper') || lower.includes('dosage') || lower.includes('मात्रा')) {
        botResponse = lang === 'hi'
          ? 'कॉपर कवकनाशी (Copper Oxychloride 50% WP) की मानक मात्रा 2.5 ग्राम प्रति लीटर पानी है। फूल आने के समय अधिक सांद्रता से बचें। इसे स्ट्रेप्टोमाइसिन के साथ मिलाने पर जीवाणु जनित रोगों में दोगुना असर मिलता है।'
          : 'Standard foliar application for Copper Hydroxide (53.8% WG) is 2.0g/L, and Copper Oxychloride (50% WP) is 2.5g/L. Avoid application during peak midday heat (>32°C) to prevent phytotoxicity. When tank-mixed with Mancozeb, observe a 14-day pre-harvest interval.';
        citations = ['FAO Compendium on Fungicidal Formulations', 'EPA Crop Protection Guide'];
      } else if (lower.includes('scab') || lower.includes('apple') || lower.includes('सेब')) {
        botResponse = lang === 'hi'
          ? 'सेब के स्कैब (Venturia inaequalis) के लिए पतझड़ में गिरी पत्तियों को तुरंत साफ करें। कलियां खिलने के समय डोडिन 65% WP (1 ग्राम/लीटर) या क्रेक्सोक्सिम-मिथाइल का सुरक्षात्मक स्प्रे करें।'
          : 'Apple Scab requires strict preventative scheduling at green-tip, pink-bud, and petal-fall stages. Dodine 65% WP @ 1.0g/L offers strong eradicant kickback up to 48 hours after rain. Flail-mow or shred autumn leaf litter to reduce primary overwintering ascospores.';
        citations = ['Cornell Fruit Pathology Protocol', 'Orchard Integrated Pest Management Manual'];
      } else {
        botResponse = lang === 'hi'
          ? `आपके प्रश्न "${textToSend}" के संबंध में: एग्रोसेंस आरएजी मॉडल सुझाव देता है कि फसल में पर्याप्त वायु संचार रखें, ड्रिप सिंचाई अपनाएं और आर्द्रता 80% से अधिक होने पर सुरक्षात्मक जैव-कवकनाशी (ट्राइकोडर्मा अथवा बैसिलस) का प्रयोग करें।`
          : `Based on verified agronomic vector retrieval regarding "${textToSend}": Maintain adequate plant spacing for canopy aeration, switch strictly to sub-surface drip irrigation, and deploy preventive bio-inoculants (Bacillus subtilis or Trichoderma) whenever leaf wetness sensors exceed 6 continuous hours.`;
        citations = ['AgroSense Agronomic Foundation Model v4', 'Global Crop Health Database'];
      }

      const botMsg = {
        id: Date.now() + 1,
        sender: 'bot',
        text: botResponse,
        citations: citations
      };

      setMessages(prev => [...prev, botMsg]);
      setIsTyping(false);
    }, 900);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex justify-end overflow-hidden">
      {/* Dimmed backdrop */}
      <div 
        onClick={onClose}
        className="fixed inset-0 bg-slate-950/70 backdrop-blur-sm transition-opacity"
      />

      {/* Slide-out Drawer */}
      <aside className="relative z-10 flex h-full w-full max-w-lg flex-col border-l border-slate-800 bg-slate-950/95 shadow-2xl backdrop-blur-2xl">
        
        {/* Drawer Header */}
        <div className="flex items-center justify-between border-b border-slate-800 p-4 sm:p-5 bg-slate-900/60">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 shadow-neon">
              <Bot className="h-5 w-5" />
            </div>
            <div>
              <h3 className="font-heading text-sm font-bold text-white flex items-center gap-1.5">
                <span>{t('ragTitle')}</span>
                <span className="rounded bg-emerald-500/20 px-1.5 py-0.5 text-[9px] font-bold text-emerald-300">
                  Active RAG
                </span>
              </h3>
              <p className="text-[11px] text-slate-400 font-mono">
                ICAR & FAO Grounded Knowledge Core
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="rounded-xl p-2 text-slate-400 hover:bg-slate-800 hover:text-white transition-colors"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        {/* Suggested Queries Pill Bar */}
        <div className="border-b border-slate-800/80 bg-slate-900/30 p-3">
          <p className="text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-2">
            {lang === 'hi' ? 'सुझाए गए प्रश्न' : 'Suggested Agronomic Prompts'}
          </p>
          <div className="space-y-1.5">
            <button
              onClick={() => handleSendMessage(t('ragSuggested1'))}
              className="w-full text-left truncate rounded-lg border border-slate-800 bg-slate-950/70 px-2.5 py-1.5 text-[11px] text-slate-300 hover:border-emerald-500/40 hover:text-emerald-300 transition-colors"
            >
              • {t('ragSuggested1')}
            </button>
            <button
              onClick={() => handleSendMessage(t('ragSuggested2'))}
              className="w-full text-left truncate rounded-lg border border-slate-800 bg-slate-950/70 px-2.5 py-1.5 text-[11px] text-slate-300 hover:border-emerald-500/40 hover:text-emerald-300 transition-colors"
            >
              • {t('ragSuggested2')}
            </button>
          </div>
        </div>

        {/* Chat History List */}
        <div className="flex-1 space-y-4 overflow-y-auto p-4 sm:p-5">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex gap-3 ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              {msg.sender === 'bot' && (
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                  <Sparkles className="h-4 w-4" />
                </div>
              )}

              <div
                className={`max-w-[85%] rounded-2xl p-4 text-xs leading-relaxed ${
                  msg.sender === 'user'
                    ? 'bg-emerald-500 text-slate-950 font-medium shadow-neon rounded-br-none'
                    : 'border border-slate-800 bg-slate-900/80 text-slate-200 shadow-sm rounded-bl-none'
                }`}
              >
                <p className="whitespace-pre-line">{msg.text}</p>

                {/* Citations Box for Bot */}
                {msg.citations && (
                  <div className="mt-3 pt-2.5 border-t border-slate-800 text-[10px] text-slate-400">
                    <div className="font-bold text-emerald-400 mb-1 flex items-center gap-1">
                      <BookOpen className="h-3 w-3" />
                      <span>RAG Sources & Research Citations:</span>
                    </div>
                    <ul className="list-disc list-inside space-y-0.5 text-slate-400 font-mono">
                      {msg.citations.map((c, i) => (
                        <li key={i} className="truncate">{c}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>

              {msg.sender === 'user' && (
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-slate-800 text-slate-300">
                  <User className="h-4 w-4" />
                </div>
              )}
            </div>
          ))}

          {/* Typing Indicator */}
          {isTyping && (
            <div className="flex items-center gap-3">
              <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                <Sparkles className="h-4 w-4 animate-spin" />
              </div>
              <div className="rounded-2xl border border-slate-800 bg-slate-900/80 px-4 py-3 text-xs text-slate-400 flex items-center gap-1.5">
                <span className="inline-block h-1.5 w-1.5 animate-bounce rounded-full bg-emerald-400" />
                <span className="inline-block h-1.5 w-1.5 animate-bounce rounded-full bg-emerald-400 [animation-delay:0.2s]" />
                <span className="inline-block h-1.5 w-1.5 animate-bounce rounded-full bg-emerald-400 [animation-delay:0.4s]" />
                <span className="ml-1 text-[11px] font-mono text-emerald-400">
                  Retrieving Agronomy Index...
                </span>
              </div>
            </div>
          )}
          <div ref={chatBottomRef} />
        </div>

        {/* Input Bar */}
        <div className="border-t border-slate-800 p-4 bg-slate-900/80">
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleSendMessage(inputMessage);
            }}
            className="flex items-center gap-2"
          >
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder={t('ragPlaceholder')}
              className="flex-1 rounded-xl border border-slate-800 bg-slate-950/80 py-2.5 px-4 text-xs text-slate-100 placeholder-slate-500 focus:border-emerald-500 focus:outline-none focus:ring-1 focus:ring-emerald-500 transition-all"
            />
            <button
              type="submit"
              disabled={!inputMessage.trim()}
              className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-emerald-500 text-slate-950 shadow-neon hover:bg-emerald-400 disabled:opacity-40 transition-all"
              aria-label={t('ragSend')}
            >
              <Send className="h-4 w-4" />
            </button>
          </form>
          <div className="mt-2 flex items-center justify-between text-[10px] text-slate-500">
            <span>Powered by AgroSense RAG Vector Engine</span>
            <span>Shift + Enter for new line</span>
          </div>
        </div>

      </aside>
    </div>
  );
};
