import apiClient from './apiClient';

export const insightsService = {
  async getInsights(reportId) {
    const response = await apiClient.get(`/insights/report/${reportId}`);
    return response.data;
  },

  async generateInsights(reportId) {
    const response = await apiClient.post(`/insights/report/${reportId}/generate`);
    return response.data;
  },
};

