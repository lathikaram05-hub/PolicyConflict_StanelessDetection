import React, { useState } from 'react';
import { UploadCloud, CheckCircle, FileText } from 'lucide-react';
import api from '../api/client';

export default function Upload() {
  const [uploading, setUploading] = useState(false);
  const [uploadedFiles, setUploadedFiles] = useState<{name: string, status: string}[]>([]);

  const handleDrop = async (e: React.DragEvent) => {
    e.preventDefault();
    const files = Array.from(e.dataTransfer.files);
    await uploadFiles(files);
  };
  
  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      const files = Array.from(e.target.files);
      await uploadFiles(files);
    }
  };

  const uploadFiles = async (files: File[]) => {
    setUploading(true);
    for (const file of files) {
      const formData = new FormData();
      formData.append('file', file);
      try {
        await api.post('/policies/upload', formData, {
          headers: { 'Content-Type': 'multipart/form-data' }
        });
        setUploadedFiles(prev => [...prev, { name: file.name, status: 'Success' }]);
      } catch (err) {
        setUploadedFiles(prev => [...prev, { name: file.name, status: 'Failed' }]);
      }
    }
    setUploading(false);
  };

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold tracking-tight mb-8">Upload Policies</h1>
      
      <div 
        className="border-2 border-dashed border-gray-300 rounded-xl p-16 text-center mt-4 transition-colors hover:bg-gray-50 hover:border-primary cursor-pointer relative bg-white"
        onDragOver={(e) => e.preventDefault()}
        onDrop={handleDrop}
      >
        <input 
          type="file" 
          multiple 
          className="absolute inset-0 w-full h-full opacity-0 cursor-pointer" 
          onChange={handleFileChange}
        />
        <UploadCloud className="mx-auto h-16 w-16 mb-4 text-primary" />
        <p className="text-lg font-medium">Drag and drop PDF or DOCX files here</p>
        <p className="text-sm text-muted-foreground mt-2">or click to browse from your computer</p>
        {uploading && <p className="mt-4 text-primary font-semibold">Uploading and extracting metadata...</p>}
      </div>

      {uploadedFiles.length > 0 && (
        <div className="mt-8">
          <h2 className="text-xl font-semibold mb-4">Upload History</h2>
          <div className="card-premium overflow-hidden">
            {uploadedFiles.map((f, i) => (
              <div key={i} className="flex items-center justify-between p-4 border-b border-border last:border-0 hover:bg-slate-50">
                <div className="flex items-center gap-3">
                  <FileText className="h-5 w-5 text-muted-foreground" />
                  <span className="font-medium">{f.name}</span>
                </div>
                {f.status === 'Success' ? (
                  <span className="flex items-center gap-1 text-success text-sm font-medium"><CheckCircle className="h-4 w-4" /> Parsed & Indexed</span>
                ) : (
                  <span className="text-critical text-sm font-medium">Upload Failed</span>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
