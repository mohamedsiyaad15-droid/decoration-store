import api from './api';

export const login = async (username, password) => {
  const response = await api.post('/auth/login/', { username, password });
  const { access, refresh } = response.data;
  localStorage.setItem('access_token', access);
  localStorage.setItem('refresh_token', refresh);
  return response.data;
};

export const logout = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
};

export const getCurrentUser = async () => {
  const response = await api.get('/auth/me/');
  return response.data;
};

export const changePassword = async (data) => {
  const response = await api.post('/auth/me/change-password/', data);
  return response.data;
};

export const enable2FA = async () => {
  const response = await api.post('/auth/me/enable-2fa/');
  return response.data;
};

export const verify2FA = async (token) => {
  const response = await api.post('/auth/me/verify-2fa/', { token });
  return response.data;
};

export const disable2FA = async () => {
  const response = await api.post('/auth/me/disable-2fa/');
  return response.data;
};
