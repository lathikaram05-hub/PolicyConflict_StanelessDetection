import React from 'react';
import { XCircle } from 'lucide-react';

export default function Compliance() {
  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold tracking-tight mb-8">Compliance Mapping</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <div className="card-premium p-6 flex flex-col">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-xl font-bold text-slate-900">ISO 27001</h3>
              <p className="text-sm text-muted-foreground">Information Security Management</p>
            </div>
            <span className="bg-green-100 text-green-700 font-bold px-3 py-1 rounded-full text-sm">87%</span>
          </div>
          <div className="w-full bg-slate-100 h-2 rounded-full mb-6">
            <div className="bg-success h-2 rounded-full" style={{ width: '87%' }}></div>
          </div>
          <h4 className="font-semibold text-sm mb-3">Missing Controls:</h4>
          <ul className="space-y-2 text-sm text-slate-700">
            <li className="flex gap-2 items-start"><XCircle className="h-4 w-4 text-critical mt-0.5 flex-shrink-0"/> A.9.4.4 Use of privileged utility programs</li>
            <li className="flex gap-2 items-start"><XCircle className="h-4 w-4 text-critical mt-0.5 flex-shrink-0"/> A.12.1.3 Capacity management</li>
          </ul>
        </div>

        <div className="card-premium p-6 flex flex-col">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-xl font-bold text-slate-900">GDPR</h3>
              <p className="text-sm text-muted-foreground">Data Protection Regulation</p>
            </div>
            <span className="bg-amber-100 text-amber-700 font-bold px-3 py-1 rounded-full text-sm">64%</span>
          </div>
          <div className="w-full bg-slate-100 h-2 rounded-full mb-6">
            <div className="bg-warning h-2 rounded-full" style={{ width: '64%' }}></div>
          </div>
          <h4 className="font-semibold text-sm mb-3">Missing Controls:</h4>
          <ul className="space-y-2 text-sm text-slate-700">
            <li className="flex gap-2 items-start"><XCircle className="h-4 w-4 text-critical mt-0.5 flex-shrink-0"/> Art. 30 Records of processing activities</li>
            <li className="flex gap-2 items-start"><XCircle className="h-4 w-4 text-critical mt-0.5 flex-shrink-0"/> Art. 35 Data protection impact assessment</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
