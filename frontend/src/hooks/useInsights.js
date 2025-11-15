import { useState, useEffect } from 'react';
import { insightsService } from '../services/insightsService';

export const useInsights = (reportId) => {
  const [insights, setInsights] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchInsights = async () => {
    if (!reportId) return;
    setLoading(true);
    setError(null);
    try {
      const data = await insightsService.getInsights(reportId);
      setInsights(data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch insights');
    } finally {
      setLoading(false);
    }
  };

  const generateInsights = async () => {
    if (!reportId) return;
    setLoading(true);
    setError(null);
    try {
      const data = await insightsService.generateInsights(reportId);
      setInsights(data);
      return data;
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate insights');
      throw err;
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (reportId) {
      fetchInsights();
    }
  }, [reportId]);

  return {
    insights,
    loading,
    error,
    fetchInsights,
    generateInsights,
  };
};

