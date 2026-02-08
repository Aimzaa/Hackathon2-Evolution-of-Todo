'use client';

import React, { createContext, useContext, useReducer, useEffect } from 'react';

interface User {
  id: number;
  email: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

interface AuthAction {
  type: string;
  payload?: any;
}

interface AuthContextType {
  state: AuthState;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => void;
  checkAuthStatus: () => void;
}

const initialState: AuthState = {
  user: null,
  token: null,
  isAuthenticated: false,
  isLoading: true,
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

const authReducer = (state: AuthState, action: AuthAction): AuthState => {
  switch (action.type) {
    case 'LOGIN_START':
      return {
        ...state,
        isLoading: true,
      };
    case 'LOGIN_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
      };
    case 'LOGIN_FAILURE':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
      };
    case 'REGISTER_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
      };
    case 'LOGOUT':
      return {
        ...initialState,
        isLoading: false,
      };
    case 'CHECK_AUTH_STATUS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: !!action.payload.token,
        isLoading: false,
      };
    default:
      return state;
  }
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  // Check authentication status on app load
  useEffect(() => {
    checkAuthStatus();
  }, []);

  const login = async (email: string, password: string) => {
    dispatch({ type: 'LOGIN_START' });

    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        let errorData = {};
        try {
          // Check if the response is JSON before parsing
          const contentType = response.headers.get('content-type');
          if (contentType && contentType.includes('application/json')) {
            errorData = await response.json();
          } else {
            // If not JSON, try to get text and create a generic error object
            const text = await response.text();
            errorData = { detail: text || `HTTP error ${response.status}`, message: `HTTP error ${response.status}` };
          }
        } catch (e) {
          // If parsing fails, create a generic error
          errorData = { detail: `HTTP error ${response.status}`, message: `HTTP error ${response.status}` };
        }
        throw new Error(errorData.detail || errorData.message || 'Login failed');
      }

      const data = await response.json();
      const token = data.access_token;

      // Store token in localStorage
      localStorage.setItem('authToken', token);

      // Extract user data from the response
      const userData = data.user;

      dispatch({
        type: 'LOGIN_SUCCESS',
        payload: {
          user: userData,
          token: token,
        },
      });

      return data;
    } catch (error) {
      dispatch({ type: 'LOGIN_FAILURE' });
      throw error;
    }
  };

  const register = async (email: string, password: string) => {
    try {
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        let errorData = {};
        try {
          // Check if the response is JSON before parsing
          const contentType = response.headers.get('content-type');
          if (contentType && contentType.includes('application/json')) {
            errorData = await response.json();
          } else {
            // If not JSON, try to get text and create a generic error object
            const text = await response.text();
            errorData = { detail: text || `HTTP error ${response.status}`, message: `HTTP error ${response.status}` };
          }
        } catch (e) {
          // If parsing fails, create a generic error
          errorData = { detail: `HTTP error ${response.status}`, message: `HTTP error ${response.status}` };
        }
        throw new Error(errorData.detail || errorData.message || 'Registration failed');
      }

      const data = await response.json();
      const token = data.access_token;

      // Store token in localStorage
      localStorage.setItem('authToken', token);

      // Extract user data from the response
      const userData = data.user;

      dispatch({
        type: 'REGISTER_SUCCESS',
        payload: {
          user: userData,
          token: token,
        },
      });

      return data;
    } catch (error) {
      dispatch({ type: 'LOGIN_FAILURE' }); // Should be REGISTER_FAILURE, but keeping consistent with login pattern
      throw error;
    }
  };

  const logout = () => {
    localStorage.removeItem('authToken');
    dispatch({ type: 'LOGOUT' });
  };

  const checkAuthStatus = () => {
    const token = localStorage.getItem('authToken');

    if (token) {
      // In a real app, you would decode the token or make a request to verify
      // For now, we'll just mock a user based on the presence of a token
      const mockUser = { id: 1, email: 'user@example.com' };

      dispatch({
        type: 'CHECK_AUTH_STATUS',
        payload: {
          user: mockUser,
          token,
        },
      });
    } else {
      dispatch({
        type: 'CHECK_AUTH_STATUS',
        payload: {
          user: null,
          token: null,
        },
      });
    }
  };

  return (
    <AuthContext.Provider
      value={{
        state,
        login,
        register,
        logout,
        checkAuthStatus,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};