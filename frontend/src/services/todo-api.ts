import axios, { AxiosResponse, AxiosInstance } from 'axios';

// Create an Axios instance with base configuration
const apiClient = axios.create({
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

// Todo-related API calls
export const todoAPI = {
  // Get all todos for the authenticated user
  async getTodos() {
    try {
      const response = await apiClient.get('/todos');
      return response;
    } catch (error: any) {
      throw error;
    }
  },

  // Create a new todo
  async createTodo(todoData: { title: string; description?: string }) {
    try {
      const response = await apiClient.post('/todos', todoData);
      return response;
    } catch (error: any) {
      throw error;
    }
  },

  // Update a todo
  async updateTodo(id: string, todoData: { title?: string; description?: string; completed?: boolean }) {
    try {
      const response = await apiClient.patch(`/todos/${id}`, todoData);
      return response;
    } catch (error: any) {
      throw error;
    }
  },

  // Toggle todo completion status
  async toggleTodoCompletion(id: string) {
    try {
      const response = await apiClient.patch(`/todos/${id}/toggle`);
      return response;
    } catch (error: any) {
      throw error;
    }
  },

  // Delete a todo
  async deleteTodo(id: string) {
    try {
      const response = await apiClient.delete(`/todos/${id}`);
      return response;
    } catch (error: any) {
      throw error;
    }
  }
};

export default apiClient;