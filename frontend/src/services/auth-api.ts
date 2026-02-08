import axios, { AxiosResponse, AxiosInstance } from 'axios';

// Create an Axios instance with base configuration
const apiClient: AxiosInstance = axios.create({
  baseURL: process.env.NEXT_PUBLIC_BACKEND_API_URL || 'http://localhost:8000/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to attach JWT token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token');

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle token expiration
apiClient.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response?.status === 401) {
      // Token might be expired, redirect to login
      localStorage.removeItem('auth_token');
      localStorage.removeItem('auth_user');
      // In a real app, you might want to redirect to login page
    }
    return Promise.reject(error);
  }
);

// Authentication-related API calls
export const authAPI = {
  // User registration
  async register(userData: { email: string; password: string }) {
    try {
      const response = await apiClient.post('/auth/signup', userData);
      // Store the token if registration is successful
      if (response.data.token) {
        localStorage.setItem('auth_token', response.data.token.access_token);
      }
      return response.data;
    } catch (error: any) {
      if (error.response) {
        // Server responded with error status
        throw error.response.data || { message: 'Server error occurred' };
      } else if (error.request) {
        // Request was made but no response received
        throw { message: 'Network error: Unable to reach server' };
      } else {
        // Something else happened
        throw { message: error.message || 'An unexpected error occurred' };
      }
    }
  },

  // User login
  async login(credentials: { email: string; password: string }) {
    try {
      const response = await apiClient.post('/auth/signin', credentials);
      // Store the token if login is successful
      if (response.data.token) {
        localStorage.setItem('auth_token', response.data.token.access_token);
      }
      return response.data;
    } catch (error: any) {
      if (error.response) {
        // Server responded with error status
        throw error.response.data || { message: 'Server error occurred' };
      } else if (error.request) {
        // Request was made but no response received
        throw { message: 'Network error: Unable to reach server' };
      } else {
        // Something else happened
        throw { message: error.message || 'An unexpected error occurred' };
      }
    }
  },

  // User logout
  async logout() {
    try {
      // Remove token from storage
      localStorage.removeItem('auth_token');
      localStorage.removeItem('auth_user');
    } catch (error: any) {
      console.error('Logout error:', error);
      throw { message: error.message || 'An error occurred during logout' };
    }
  }
};

// Protected API calls
export const protectedAPI = {
  // Example of a protected endpoint call
  async getUserProfile() {
    try {
      const response = await apiClient.get('/users/me');
      return response.data;
    } catch (error: any) {
      throw error.response?.data || error;
    }
  },

  // Example of getting protected resource
  async getProtectedResource() {
    try {
      const response = await apiClient.get('/protected/resource');
      return response.data;
    } catch (error: any) {
      throw error.response?.data || error;
    }
  }
};

export default apiClient;