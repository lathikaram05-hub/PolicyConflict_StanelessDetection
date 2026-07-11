import React, { useEffect, useState } from 'react';
import { AlertCircle, FileWarning } from 'lucide-react';
import api from '../api/client';

export default function Analysis() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    api.get('/policies/analysis').then(res => setData(res.data)).catch(console.error);
  }, []);

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold tracking-tight mb-8">Analysis & Conflicts</h1>
      
      <div className="space-y-6">
        <section>
          <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
            <AlertCircle className="h-5 w-5 text-critical" /> Critical Conflicts
          </h2>
          {data?.conflicts?.length ? data.conflicts.map((c: any, i: number) => (
            <div key={i} className="card-premium p-6 border-l-4 border-l-critical mb-4 shadow-sm">
              <h3 className="font-semibold text-lg text-critical">{c.type}</h3>
              <p className="mt-2 font-medium">Involved Policies: <span className="font-normal text-muted-foreground">{c.policies_involved.join(', ')}</span></p>
              <div className="mt-4 p-4 bg-slate-50 rounded-lg border border-border text-sm">
                <span className="font-semibold">Evidence:</span> {c.evidence}
              </div>
              <div className="mt-4 text-sm bg-blue-50 p-4 rounded-lg border border-blue-100">
                <span className="font-semibold text-primary">Recommendation:</span> {c.recommendation}
              </div>
            </div>
          )) : (
            <div className="card-premium p-6 text-muted-foreground">No conflicts detected!</div>
          )}
        </section>

        <section>
          <h2 className="text-xl font-semibold mb-4 flex items-center gap-2 mt-12">
            <FileWarning className="h-5 w-5 text-warning" /> Redundancies
          </h2>
          {data?.redundancies?.length ? data.redundancies.map((r: any, i: number) => (
            <div key={i} className="card-premium p-6 border-l-4 border-l-warning mb-4 shadow-sm">
              <p className="font-medium">Involved Policies: <span className="font-normal text-muted-foreground">{r.policies_involved.join(', ')}</span></p>
              <div className="mt-4 p-4 bg-slate-50 rounded-lg border border-border text-sm">
                <span className="font-semibold">Evidence:</span> {r.evidence}
              </div>
              <div className="mt-4 text-sm bg-blue-50 p-4 rounded-lg border border-blue-100">
                <span className="font-semibold text-primary">Recommendation:</span> {r.recommendation}
              </div>
            </div>
          )) : (
            <div className="card-premium p-6 text-muted-foreground">No redundancies detected!</div>
          )}
        </section>
      </div>
    </div>
  );
}
