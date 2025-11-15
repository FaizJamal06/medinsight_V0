import apiClient from './apiClient';

export const patientService = {
  async getPatients(skip = 0, limit = 100) {
    const response = await apiClient.get('/patients', {
      params: { skip, limit },
    });
    return response.data;
  },

  async getPatient(patientId) {
    const response = await apiClient.get(`/patients/${patientId}`);
    return response.data;
  },

  async createPatient(patientData) {
    const response = await apiClient.post('/patients', patientData);
    return response.data;
  },

  async updatePatient(patientId, patientData) {
    const response = await apiClient.put(`/patients/${patientId}`, patientData);
    return response.data;
  },
};

