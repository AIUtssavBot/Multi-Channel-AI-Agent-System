// ============================================================================
// src/components/Interface/DynamicUpload.jsx - File Upload Dialog
// ============================================================================

import React, { useState } from 'react';
import { Upload, X, FileText, Loader } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { uploadFile } from '../../services/api';
import './DynamicUpload.css';

const DynamicUpload = ({ onClose, onUpload }) => {
  const [file, setFile] = useState(null);
  const [dragging, setDragging] = useState(false);
  const [uploading, setUploading] = useState(false);

  const handleDrop = (e) => {
    e.preventDefault();
    setDragging(false);
    const droppedFile = e.dataTransfer.files[0];
    setFile(droppedFile);
  };

  const handleFileSelect = (e) => {
    const selectedFile = e.target.files[0];
    setFile(selectedFile);
  };

  const handleUpload = async () => {
    if (!file) return;
    
    setUploading(true);
    try {
      const result = await uploadFile(file);
      onUpload(result);
      onClose();
    } catch (error) {
      console.error('Upload failed:', error);
      alert('Upload failed. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <AnimatePresence>
      <motion.div
        className="upload-overlay"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        onClick={onClose}
      >
        <motion.div
          className="upload-card"
          initial={{ scale: 0.8, rotateX: -15, y: 50 }}
          animate={{ scale: 1, rotateX: 0, y: 0 }}
          exit={{ scale: 0.8, rotateX: 15, y: 50 }}
          transition={{ type: "spring", duration: 0.5 }}
          onClick={(e) => e.stopPropagation()}
        >
          <button onClick={onClose} className="close-btn">
            <X size={24} />
          </button>

          <div className="upload-header">
            <Upload size={32} />
            <h3>Upload Your File</h3>
            <p>Drag and drop or click to select</p>
          </div>

          <div
            className={`drop-zone ${dragging ? 'dragging' : ''}`}
            onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
            onDragLeave={() => setDragging(false)}
            onDrop={handleDrop}
          >
            {file ? (
              <div className="file-preview">
                <FileText size={48} />
                <p className="file-name">{file.name}</p>
                <p className="file-size">{(file.size / 1024).toFixed(2)} KB</p>
              </div>
            ) : (
              <>
                <Upload size={48} className="upload-icon" />
                <p>Drop your file here</p>
              </>
            )}
          </div>

          <input
            type="file"
            onChange={handleFileSelect}
            accept=".csv,.xlsx,.xls,.pdf,.png,.jpg"
            hidden
            id="file-input"
          />

          <div className="upload-actions">
            {!file && (
              <label htmlFor="file-input" className="select-btn">
                Select File
              </label>
            )}
            {file && (
              <>
                <label htmlFor="file-input" className="change-btn">
                  Change File
                </label>
                <button 
                  onClick={handleUpload} 
                  className="upload-btn"
                  disabled={uploading}
                >
                  {uploading ? (
                    <>
                      <Loader size={20} className="spinner" />
                      Uploading...
                    </>
                  ) : (
                    'Upload & Analyze'
                  )}
                </button>
              </>
            )}
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
};

export default DynamicUpload;