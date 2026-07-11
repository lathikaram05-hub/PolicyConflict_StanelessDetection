import React, { useState } from 'react';
import { Send, Bot, User } from 'lucide-react';
import api from '../api/client';

export default function Chat() {
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState<{role: 'user' | 'bot', text: string, metadata?: any}[]>([
    { role: 'bot', text: 'Hello! I am AI Policy Guardian. Ask me anything about your uploaded security policies.' }
  ]);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!query.trim()) return;
    
    const userMsg = query;
    setQuery('');
    setMessages(prev => [...prev, { role: 'user', text: userMsg }]);
    setLoading(true);

    try {
      const res = await api.post('/chat/', { query: userMsg });
      setMessages(prev => [...prev, { 
        role: 'bot', 
        text: res.data.answer,
        metadata: res.data
      }]);
    } catch (err) {
      setMessages(prev => [...prev, { role: 'bot', text: 'Sorry, I encountered an error communicating with the backend.' }]);
    }
    setLoading(false);
  };

  return (
    <div className="p-8 h-[calc(100vh-2rem)] flex flex-col">
      <h1 className="text-3xl font-bold tracking-tight mb-8">AI Policy Chatbot</h1>
      
      <div className="flex-1 card-premium flex flex-col overflow-hidden shadow-sm">
        <div className="flex-1 p-6 overflow-y-auto bg-slate-50 space-y-6">
          {messages.map((m, i) => (
            <div key={i} className={`flex gap-4 ${m.role === 'user' ? 'justify-end' : ''}`}>
              {m.role === 'bot' && <div className="h-10 w-10 rounded-full bg-primary flex items-center justify-center text-white flex-shrink-0 shadow-sm"><Bot size={20} /></div>}
              <div className={`max-w-[80%] rounded-2xl p-4 shadow-sm border border-border ${m.role === 'user' ? 'bg-primary text-white border-transparent' : 'bg-white text-foreground'}`}>
                <p className="whitespace-pre-wrap">{m.text}</p>
                {m.metadata && (
                  <div className="mt-4 pt-4 border-t border-gray-100 text-sm">
                    <p className="text-primary font-medium mb-1 flex items-center gap-2">Explainability Data</p>
                    <p><span className="font-semibold text-slate-700">Confidence:</span> {(m.metadata.confidence * 100).toFixed(1)}%</p>
                    <p className="mt-1"><span className="font-semibold text-slate-700">Evidence:</span> <span className="text-muted-foreground">{m.metadata.evidence}</span></p>
                    <p className="mt-1"><span className="font-semibold text-slate-700">Business Impact:</span> <span className="text-muted-foreground">{m.metadata.business_impact}</span></p>
                  </div>
                )}
              </div>
              {m.role === 'user' && <div className="h-10 w-10 rounded-full bg-slate-200 flex items-center justify-center text-slate-600 flex-shrink-0"><User size={20} /></div>}
            </div>
          ))}
          {loading && (
            <div className="flex gap-4">
              <div className="h-10 w-10 rounded-full bg-primary flex items-center justify-center text-white flex-shrink-0"><Bot size={20} /></div>
              <div className="bg-white p-4 rounded-2xl shadow-sm border border-border text-muted-foreground flex items-center gap-2">
                <span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce"></span>
                <span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce" style={{animationDelay: '0.2s'}}></span>
                <span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce" style={{animationDelay: '0.4s'}}></span>
              </div>
            </div>
          )}
        </div>
        
        <div className="p-4 bg-white border-t border-border flex items-center gap-4">
          <input 
            type="text" 
            className="flex-1 border border-border rounded-xl px-4 py-3 outline-none focus:border-primary transition-colors focus:ring-1 focus:ring-primary shadow-sm"
            placeholder="Ask a question about your policies..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          />
          <button 
            className="btn-primary flex items-center gap-2 px-6 py-3 rounded-xl disabled:opacity-50 shadow-sm"
            onClick={handleSend}
            disabled={loading || !query.trim()}
          >
            <Send size={18} /> Send
          </button>
        </div>
      </div>
    </div>
  );
}
