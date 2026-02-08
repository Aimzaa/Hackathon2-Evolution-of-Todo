'use client';

import React, { createContext, useContext, useReducer, ReactNode } from 'react';

interface User {
  id: number;
  email: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  loading: boolean;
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
}

const initialState: AuthState = {
  user: null,
  token: null,
  isAuthenticated: false,
  loading: true,
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

const authReducer = (state: AuthState, action: AuthAction): AuthState => {
  switch (action.type) {
    case 'LOGIN_START':
      return { ...state, loading: true };
    case 'LOGIN_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        loading: false,
      };
    case 'REGISTER_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        loading: false,
      };
    case 'AUTH_ERROR':
    case 'LOGOUT':
      return {
        ...initialState,
        loading: false,
      };
    case 'SET_LOADING':
      return { ...state, loading: action.payload };
    default:
      return state;
  }
};

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  const login = async (email: string, password: string) => {
    try {
      dispatch({ type: 'LOGIN_START' });

      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (response.ok) {
        const { access_token } = data;

        localStorage.setItem('token', access_token);

        // Decode JWT to get user info (basic implementation)
        const tokenParts = access_token.split('.');
        let user = null;

        if (tokenParts.length === 3) {
          try {
            const payload = JSON.parse(atob(tokenParts[1]));
            user = { id: payload.userId || 1, email: payload.sub || email };
          } catch (e) {
            console.error('Error decoding token', e);
            // Fallback to a default user
            user = { id: 1, email };
          }
        }

        dispatch({
          type: 'LOGIN_SUCCESS',
          payload: { user, token: access_token },
        });
      } else {
        throw new Error(data.detail || 'Login failed');
      }
    } catch (error) {
      console.error('Login error:', error);
      dispatch({ type: 'AUTH_ERROR' });
      throw error;
    }
  };

  const register = async (email: string, password: string) => {
    try {
      dispatch({ type: 'LOGIN_START' });

      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (response.ok) {
        const { access_token } = data;

        localStorage.setItem('token', access_token);

        // Decode JWT to get user info (basic implementation)
        const tokenParts = access_token.split('.');
        let user = null;

        if (tokenParts.length === 3) {
          try {
            const payload = JSON.parse(atob(tokenParts[1]));
            user = { id: payload.userId || 1, email: payload.sub || email };
          } catch (e) {
            console.error('Error decoding token', e);
            // Fallback to a default user
            user = { id: 1, email };
          }
        }

        dispatch({
          type: 'REGISTER_SUCCESS',
          payload: { user, token: access_token },
        });
      } else {
        throw new Error(data.detail || 'Registration failed');
      }
    } catch (error) {
      console.error('Registration error:', error);
      dispatch({ type: 'AUTH_ERROR' });
      throw error;
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    dispatch({ type: 'LOGOUT' });
  };

  // Check for existing token on initial load
  React.useEffect(() => {
    try {
      const token = localStorage.getItem('token');
      if (token) {
        // Decode token to get user info
        const tokenParts = token.split('.');
        let user = null;

        if (tokenParts.length === 3) {
          try {
            const payload = JSON.parse(atob(tokenParts[1]));
            user = { id: payload.userId || 1, email: payload.sub || 'user@example.com' };
          } catch (e) {
            console.error('Error decoding token', e);
            user = { id: 1, email: 'user@example.com' };
          }
        }

        dispatch({
          type: 'LOGIN_SUCCESS',
          payload: { user, token },
        });
      } else {
        dispatch({ type: 'SET_LOADING', payload: false });
      }
    } catch (error) {
      console.error('Error in auth initialization', error);
      // Ensure loading is set to false in case of any error
      dispatch({ type: 'SET_LOADING', payload: false });
    }
  }, []);

  const value = {
    state,
    login,
    register,
    logout,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};