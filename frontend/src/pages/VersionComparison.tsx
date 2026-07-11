import React, { useState } from 'react';

export default function VersionComparison() {
  const [original] = useState(`Passwords must be at least 8 characters long.
They should be rotated every 90 days.
TLS 1.0 is acceptable for legacy systems.`);

  const [harmonized] = useState(`Passwords MUST be at least 12 characters long.
Passwords MUST be rotated every 90 days.
All systems MUST use TLS 1.2 or higher. TLS 1.0 is strictly prohibited.`);

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold tracking-tight mb-8">Version Comparison & Impact Analysis</h1>
      
      <div className="grid grid-cols-2 gap-6">
        <div className="card-premium p-6 border-t-4 border-t-slate-300">
          <h2 className="font-bold text-lg mb-4 text-slate-700">Original Policy (v1.0)</h2>
          <div className="bg-slate-50 p-4 rounded-lg text-sm font-mono whitespace-pre-wrap text-slate-600 border border-border">
            {original}
          </div>
        </div>

        <div className="card-premium p-6 border-t-4 border-t-success shadow-[0_4px_14px_rgba(16,185,129,0.1)]">
          <h2 className="font-bold text-lg mb-4 text-success">AI Harmonized Policy (v1.1)</h2>
          <div className="bg-green-50 p-4 rounded-lg text-sm font-mono whitespace-pre-wrap text-slate-800 border border-green-100">
            {harmonized.split('\n').map((line, i) => {
              if (line.includes('12 characters') || line.includes('TLS 1.2')) {
                return <span key={i} className="bg-green-200 block p-1 -mx-1 px-1 rounded font-semibold text-green-900">{line}</span>;
              }
              return <span key={i} className="block p-1">{line}</span>;
            })}
          </div>
        </div>
      </div>

      <div className="mt-8 card-premium p-6 border border-primary/20 bg-blue-50/30">
        <h3 className="font-bold text-lg mb-2 text-primary">Impact Analysis</h3>
        <p className="text-slate-700 text-sm leading-relaxed">Harmonizing these rules will require updating authentication mechanisms on 3 legacy systems. Expected business impact is moderate, but risk reduction is significant. This directly addresses the conflicting constraints between Password Policy v2 and Encryption Standard, ensuring regulatory alignment with ISO 27001.</p>
        <div className="mt-6 flex gap-4">
          <button className="btn-primary">Approve Changes</button>
          <button className="btn-outline">Request Human Review</button>
        </div>
      </div>
    </div>
  );
}
