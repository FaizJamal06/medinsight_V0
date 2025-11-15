import apiClient from './apiClient';

export const reportService = {
  async getPatientReports(patientId) {
    const response = await apiClient.get(`/reports/patient/${patientId}`);
    return response.data;
  },

  async getReport(reportId) {
    const response = await apiClient.get(`/reports/${reportId}`);
    return response.data;
  },

  async getReportWithData(reportId) {
    const response = await apiClient.get(`/reports/${reportId}/full`);
    return response.data;
  },

  async getPatientReportsWithData(patientId) {
    const response = await apiClient.get(`/reports/patient/${patientId}/full`);
    return response.data;
  },

  async uploadReport(patientId, file) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('patient_id', patientId.toString());
    const response = await apiClient.post('/uploads', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
};

