'use client';

import React, { createContext, useContext, useEffect, useState, ReactNode } from 'react';

interface User {
  id: string;
  email: string;
}

interface AuthContextType {
  user: User | null;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
  loading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    // Check for existing session on mount
    const storedToken = localStorage.getItem('auth_token');
    const storedUser = localStorage.getItem('auth_user');

    if (storedToken && storedUser) {
      try {
        setToken(storedToken);
        setUser(JSON.parse(storedUser));
      } catch (error) {
        console.error('Error parsing stored auth data:', error);
        // Clear invalid data
        localStorage.removeItem('auth_token');
        localStorage.removeItem('auth_user');
      }
    }

    setLoading(false);
  }, []);

  const login = async (email: string, password: string) => {
    setLoading(true);
    try {
      // Import the authAPI service and call login
      const authModule = await import('@/services/auth-api');
      const data = await authModule.authAPI.login({ email, password });

      // Extract token from response
      const token = data.token?.access_token || data.access_token;
      setToken(token);
      setUser({ id: data.user?.id || 'temp', email: data.user?.email || email });
      localStorage.setItem('auth_token', token);
      localStorage.setItem('auth_user', JSON.stringify({ id: data.user?.id || 'temp', email: data.user?.email || email }));
    } catch (error) {
      console.error('Login error:', error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const register = async (email: string, password: string) => {
    setLoading(true);
    try {
      // Import the authAPI service and call register
      const authModule = await import('@/services/auth-api');
      const data = await authModule.authAPI.register({ email, password });

      // Extract token from response
      const token = data.token?.access_token || data.access_token;
      setToken(token);
      setUser({ id: data.user?.id || 'temp', email: data.user?.email || email });
      localStorage.setItem('auth_token', token);
      localStorage.setItem('auth_user', JSON.stringify({ id: data.user?.id || 'temp', email: data.user?.email || email }));
    } catch (error) {
      console.error('Registration error:', error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const logout = async () => {
    try {
      // Import the authAPI service and call logout
      const authModule = await import('@/services/auth-api');
      await authModule.authAPI.logout();
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      setToken(null);
      setUser(null);
      localStorage.removeItem('auth_token');
      localStorage.removeItem('auth_user');
    }
  };

  const isAuthenticated = !!user && !!token;

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        login,
        register,
        logout,
        isAuthenticated,
        loading,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);

  // If context is undefined, return a default state instead of throwing an error
  if (context === undefined) {
    // Return a default context that simulates unauthenticated state
    // This allows components to gracefully handle missing provider
    return {
      user: null,
      token: null,
      login: async () => {
        console.error('AuthProvider not available. Please ensure your component is wrapped in AuthProvider.');
      },
      register: async () => {
        console.error('AuthProvider not available. Please ensure your component is wrapped in AuthProvider.');
      },
      logout: () => {},
      isAuthenticated: false,
      loading: false,
    };
  }

  return context;
};