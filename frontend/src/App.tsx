import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { FileText, Activity, ShieldCheck, Share2, UploadCloud, MessageSquare } from 'lucide-react';
import Dashboard from './pages/Dashboard';
import Upload from './pages/Upload';
import Analysis from './pages/Analysis';
import Compliance from './pages/Compliance';
import VersionComparison from './pages/VersionComparison';
import Graph from './pages/Graph';
import Chat from './pages/Chat';

const Layout = ({ children }: { children: React.ReactNode }) => {
  const location = useLocation();
  const getNavClass = (path: string) => {
    const isActive = location.pathname === path;
    return `flex items-center gap-3 px-3 py-2.5 rounded-lg transition-all text-sm font-medium ${isActive ? 'bg-white shadow-sm text-primary font-semibold' : 'text-foreground hover:bg-slate-50'}`;
  };

  return (
    <div className="flex h-screen bg-background text-foreground">
      <aside className="w-64 border-r border-border bg-surface p-6 flex flex-col shadow-[1px_0_10px_rgba(0,0,0,0.02)] z-10 relative">
        <div className="flex items-center gap-3 font-bold text-lg mb-10 text-primary">
          <div className="bg-primary text-white p-1.5 rounded-lg shadow-sm">
            <ShieldCheck className="h-5 w-5" />
          </div>
          AI Policy Guardian
        </div>
        <nav className="flex flex-col gap-1.5 flex-1">
          <Link to="/" className={getNavClass('/')}><Activity className="h-4 w-4" /> Dashboard</Link>
          <Link to="/upload" className={getNavClass('/upload')}><UploadCloud className="h-4 w-4" /> Upload</Link>
          <Link to="/analysis" className={getNavClass('/analysis')}><FileText className="h-4 w-4" /> Analysis</Link>
          <Link to="/compare" className={getNavClass('/compare')}><FileText className="h-4 w-4" /> Harmonize</Link>
          <Link to="/compliance" className={getNavClass('/compliance')}><ShieldCheck className="h-4 w-4" /> Compliance</Link>
          <Link to="/graph" className={getNavClass('/graph')}><Share2 className="h-4 w-4" /> Graph</Link>
          <Link to="/chat" className={getNavClass('/chat')}><MessageSquare className="h-4 w-4" /> Chatbot</Link>
        </nav>
        <div className="mt-auto text-xs text-muted-foreground pt-6 border-t border-border flex flex-col gap-1">
          <span className="font-semibold text-slate-500">Hackathon Build</span>
          Powered by local Hugging Face NLP and BGE Vectors
        </div>
      </aside>
      <main className="flex-1 overflow-y-auto bg-slate-50">
        <div className="max-w-7xl mx-auto h-full">
          {children}
        </div>
      </main>
    </div>
  );
};

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/upload" element={<Upload />} />
          <Route path="/analysis" element={<Analysis />} />
          <Route path="/compare" element={<VersionComparison />} />
          <Route path="/compliance" element={<Compliance />} />
          <Route path="/graph" element={<Graph />} />
          <Route path="/chat" element={<Chat />} />
        </Routes>
      </Layout>
    </Router>
  );
}

export default App;
