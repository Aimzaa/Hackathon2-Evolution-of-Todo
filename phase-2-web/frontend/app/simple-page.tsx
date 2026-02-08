'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import Link from 'next/link';

export default function SimpleHome() {
  const { state: authState } = useAuth();
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Simulate quick initialization
    const timer = setTimeout(() => {
      setLoading(false);
    }, 500);

    return () => clearTimeout(timer);
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-lg text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">Todo App</h1>
          <nav>
            {authState.isAuthenticated ? (
              <div className="flex items-center space-x-4">
                <span className="text-gray-600">Welcome!</span>
                <Link href="/todos" className="text-blue-600 hover:text-blue-800 font-medium">
                  My Todos
                </Link>
              </div>
            ) : (
              <div className="space-x-4">
                <Link href="/login" className="text-blue-600 hover:text-blue-800 font-medium">
                  Login
                </Link>
                <Link href="/signup" className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700">
                  Sign Up
                </Link>
              </div>
            )}
          </nav>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center">
          <h2 className="text-4xl font-bold text-gray-800 mb-4">Welcome to the Todo App</h2>
          <p className="text-lg text-gray-600 mb-8">
            {authState.isAuthenticated
              ? "Manage your tasks efficiently!"
              : "Sign in to manage your tasks"}
          </p>

          {!authState.isAuthenticated && (
            <div className="space-x-4">
              <Link
                href="/login"
                className="inline-block bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 font-medium"
              >
                Login
              </Link>
              <Link
                href="/login"
                className="inline-block bg-white text-blue-600 px-6 py-3 rounded-lg border border-blue-600 hover:bg-blue-50 font-medium"
              >
                Register
              </Link>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}