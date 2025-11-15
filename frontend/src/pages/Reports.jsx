import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { patientService } from '../services/patientService';
import { useUpload } from '../hooks/useUpload';
import { UploadWidget } from '../components/Upload/UploadWidget';
import { ArrowLeft } from 'lucide-react';

export const Reports = () => {
  const navigate = useNavigate();
  const [patients, setPatients] = useState([]);
  const [selectedPatientId, setSelectedPatientId] = useState(null);
  const { uploadFile, uploading, progress, error: uploadError } = useUpload();

  useEffect(() => {
    const fetchPatients = async () => {
      try {
        const data = await patientService.getPatients();
        setPatients(data);
        if (data.length > 0) {
          setSelectedPatientId(data[0].id);
        }
      } catch (error) {
        console.error('Failed to fetch patients:', error);
      }
    };
    fetchPatients();
  }, []);

  const handleUpload = async (file) => {
    if (!selectedPatientId) {
      alert('Please select a patient first');
      return;
    }

    try {
      await uploadFile(selectedPatientId, file);
      alert('File uploaded successfully!');
      navigate(`/patient/${selectedPatientId}`);
    } catch (error) {
      console.error('Upload failed:', error);
    }
  };

  return (
    <div className="min-h-screen bg-background p-4 md:p-8">
      <div className="max-w-4xl mx-auto">
        <button
          onClick={() => navigate('/dashboard')}
          className="flex items-center gap-2 text-muted-foreground hover:text-foreground mb-6"
        >
          <ArrowLeft className="w-4 h-4" />
          Back to Dashboard
        </button>

        <div className="mb-8">
          <h1 className="text-3xl font-bold text-foreground mb-2">Upload Report</h1>
          <p className="text-muted-foreground">Upload medical reports for analysis</p>
        </div>

        <div className="bg-card border border-border rounded-lg p-6 mb-6">
          <label className="block text-sm font-medium mb-2 text-foreground">
            Select Patient
          </label>
          <select
            value={selectedPatientId || ''}
            onChange={(e) => setSelectedPatientId(Number(e.target.value))}
            className="w-full px-4 py-2 border border-input rounded-lg bg-background text-foreground focus:outline-none focus:ring-2 focus:ring-ring"
          >
            <option value="">Select a patient...</option>
            {patients.map((patient) => (
              <option key={patient.id} value={patient.id}>
                {patient.first_name} {patient.last_name} ({patient.patient_id})
              </option>
            ))}
          </select>
        </div>

        {uploadError && (
          <div className="mb-6 p-4 bg-destructive/10 border border-destructive/20 rounded-lg text-destructive">
            {uploadError}
          </div>
        )}

        <div className="bg-card border border-border rounded-lg p-6">
          <UploadWidget
            onUpload={handleUpload}
            uploading={uploading}
            progress={progress}
          />
        </div>
      </div>
    </div>
  );
};

