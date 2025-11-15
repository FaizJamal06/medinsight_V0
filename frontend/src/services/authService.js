import apiClient from './apiClient';

export const authService = {
  async login(email, password, mfaCode = null) {
    const response = await apiClient.post('/auth/login', {
      email,
      password,
      mfa_code: mfaCode,
    });
    const { access_token, refresh_token } = response.data;
    localStorage.setItem('access_token', access_token);
    localStorage.setItem('refresh_token', refresh_token);
    return response.data;
  },

  async register(userData) {
    const response = await apiClient.post('/auth/register', userData);
    return response.data;
  },

  async logout() {
    try {
      await apiClient.post('/auth/logout');
    } finally {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
    }
  },

  isAuthenticated() {
    return !!localStorage.getItem('access_token');
  },
};

