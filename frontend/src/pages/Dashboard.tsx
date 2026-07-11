import React, { useEffect, useState } from 'react';
import { Activity, ShieldAlert, FileWarning, TrendingUp, Download, CheckCircle, Clock } from 'lucide-react';
import api from '../api/client';

export default function Dashboard() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    api.get('/policies/analysis').then(res => setData(res.data)).catch(console.error);
  }, []);

  const handleExportPDF = () => {
    window.open('http://localhost:8000/api/v1/reports/export/pdf', '_blank');
  };

  const handleExportCSV = () => {
    window.open('http://localhost:8000/api/v1/reports/export/csv', '_blank');
  };

  return (
    <div className="p-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold tracking-tight">Dashboard & Executive Summary</h1>
        <div className="flex gap-4">
          <button onClick={handleExportCSV} className="btn-outline flex items-center gap-2"><Download size={16}/> Export CSV</button>
          <button onClick={handleExportPDF} className="btn-primary flex items-center gap-2"><Download size={16}/> Export PDF Report</button>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="card-premium p-6 flex flex-col relative overflow-hidden bg-white shadow-sm border border-border">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-sm font-medium text-muted-foreground">Health Score</h3>
            <Activity className="h-5 w-5 text-primary" />
          </div>
          <p className="text-4xl font-bold">{data?.health_score ?? 95}%</p>
          <div className="mt-2 text-sm text-success flex items-center gap-1 font-medium">
            <TrendingUp className="h-4 w-4" /> +2% from last month
          </div>
        </div>

        <div className="card-premium p-6 flex flex-col bg-white shadow-sm border border-border">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-sm font-medium text-muted-foreground">Conflicts</h3>
            <ShieldAlert className="h-5 w-5 text-critical" />
          </div>
          <p className="text-4xl font-bold">{data?.conflicts?.length ?? 1}</p>
          <div className="mt-2 text-sm text-critical font-medium">Requires immediate attention</div>
        </div>

        <div className="card-premium p-6 flex flex-col bg-white shadow-sm border border-border">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-sm font-medium text-muted-foreground">Redundancies</h3>
            <FileWarning className="h-5 w-5 text-warning" />
          </div>
          <p className="text-4xl font-bold">{data?.redundancies?.length ?? 2}</p>
          <div className="mt-2 text-sm text-muted-foreground font-medium">Opportunities to consolidate</div>
        </div>

        <div className="card-premium p-6 flex flex-col bg-white shadow-sm border border-border">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-sm font-medium text-muted-foreground">Stale Tech</h3>
            <Activity className="h-5 w-5 text-muted-foreground" />
          </div>
          <p className="text-4xl font-bold">{data?.stale_technologies?.length ?? 3}</p>
          <div className="mt-2 text-sm text-muted-foreground font-medium">Deprecated protocols found</div>
        </div>
      </div>

      <div className="grid grid-cols-3 gap-8">
        <div className="col-span-2 space-y-8">
          <div className="card-premium p-6 bg-white shadow-sm border border-border">
            <h2 className="text-xl font-semibold mb-4 text-slate-800">Risk Heatmap & Impact Analysis</h2>
            <div className="grid grid-cols-3 grid-rows-3 gap-2 h-48 rounded-xl overflow-hidden shadow-inner bg-slate-100 p-2">
              <div className="bg-red-500 rounded flex items-center justify-center text-white text-xs font-bold shadow-sm">High Impact / High Prob</div>
              <div className="bg-orange-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-yellow-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-orange-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-yellow-400 rounded flex items-center justify-center text-yellow-900 text-xs font-bold shadow-sm">Med Impact / Med Prob</div>
              <div className="bg-green-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-yellow-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-green-400 rounded shadow-sm opacity-50"></div>
              <div className="bg-green-500 rounded flex items-center justify-center text-white text-xs font-bold shadow-sm">Low Impact / Low Prob</div>
            </div>
            <p className="text-xs text-muted-foreground mt-4 text-center">Business Impact vs Probability of Exploit based on current policy conflicts.</p>
          </div>

          <div className="card-premium p-6 bg-white shadow-sm border border-border">
            <h2 className="text-xl font-semibold mb-4 text-slate-800">Smart AI Recommendations</h2>
            <div className="space-y-4">
              <div className="p-4 border border-border rounded-xl bg-red-50">
                <h4 className="font-medium text-critical flex items-center gap-2"><ShieldAlert size={16}/> Resolve Password Length Conflict</h4>
                <p className="text-sm text-muted-foreground mt-2">Harmonize the minimum password length between "Password Policy v2" and "Encryption Standard". AI has generated a proposed unified rule.</p>
              </div>
              <div className="p-4 border border-border rounded-xl bg-orange-50">
                <h4 className="font-medium text-warning flex items-center gap-2"><FileWarning size={16}/> Upgrade Deprecated Protocols</h4>
                <p className="text-sm text-muted-foreground mt-2">3 policies currently reference TLS 1.0 or SHA1. Automatically update references to TLS 1.2+ and SHA-256 via the Harmonizer.</p>
              </div>
            </div>
          </div>
        </div>

        <div className="col-span-1 space-y-8">
          <div className="card-premium p-6 bg-white shadow-sm border border-border h-full">
            <h2 className="text-xl font-semibold mb-6 text-slate-800">Activity & Audit Log</h2>
            <div className="relative border-l-2 border-slate-200 ml-3 space-y-8 pb-2">
              <div className="relative pl-6">
                <span className="absolute -left-2.5 top-1 w-5 h-5 rounded-full bg-success flex items-center justify-center ring-4 ring-white shadow-sm"><CheckCircle size={12} className="text-white"/></span>
                <p className="text-sm font-medium text-slate-900">Policy Analyzed</p>
                <p className="text-xs text-muted-foreground mt-1">AI detected 1 conflict in Encryption Standard.</p>
                <p className="text-xs text-slate-400 mt-1 font-medium">10 mins ago</p>
              </div>
              <div className="relative pl-6">
                <span className="absolute -left-2.5 top-1 w-5 h-5 rounded-full bg-primary flex items-center justify-center ring-4 ring-white shadow-sm"><Clock size={12} className="text-white"/></span>
                <p className="text-sm font-medium text-slate-900">Review Scheduler Triggered</p>
                <p className="text-xs text-muted-foreground mt-1 leading-relaxed">Password Policy v2 is due for manual review in 14 days.</p>
                <p className="text-xs text-slate-400 mt-1 font-medium">2 hours ago</p>
              </div>
              <div className="relative pl-6">
                <span className="absolute -left-2.5 top-1 w-5 h-5 rounded-full bg-slate-400 flex items-center justify-center ring-4 ring-white shadow-sm"><CheckCircle size={12} className="text-white"/></span>
                <p className="text-sm font-medium text-slate-900">System Initialized</p>
                <p className="text-xs text-muted-foreground mt-1">Connected to local FAISS index.</p>
                <p className="text-xs text-slate-400 mt-1 font-medium">Yesterday</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
