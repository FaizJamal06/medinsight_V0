import { useState } from 'react';
import { reportService } from '../services/reportService';

export const useUpload = () => {
  const [uploading, setUploading] = useState(false);
  const [progress, setProgress] = useState(0);
  const [error, setError] = useState(null);

  const uploadFile = async (patientId, file) => {
    setUploading(true);
    setProgress(0);
    setError(null);

    try {
      // Simulate progress (in production, use actual upload progress)
      const progressInterval = setInterval(() => {
        setProgress((prev) => {
          if (prev >= 90) {
            clearInterval(progressInterval);
            return 90;
          }
          return prev + 10;
        });
      }, 200);

      const result = await reportService.uploadReport(patientId, file);
      setProgress(100);
      clearInterval(progressInterval);
      return result;
    } catch (err) {
      setError(err.response?.data?.detail || 'Upload failed');
      throw err;
    } finally {
      setUploading(false);
    }
  };

  return {
    uploadFile,
    uploading,
    progress,
    error,
  };
};

