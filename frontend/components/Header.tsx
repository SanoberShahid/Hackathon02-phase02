'use client';
import Link from 'next/link';
import { removeAuthToken } from '@/lib/auth';

export const Header = () => {
  const handleLogout = () => {
    removeAuthToken();
    window.location.href = '/login'; // Force reload to ensure full state reset
  };

  // Check auth status here or rely on a global auth provider
  const isAuthenticated = typeof window !== 'undefined' ? !!localStorage.getItem('jwt_token') : false;

  return (
    <header className="bg-white dark:bg-gray-800 shadow-md rounded-lg mb-8">
      <nav className="mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <div className="flex items-center">
            <Link href="/dashboard" className="text-2xl font-bold text-gray-900 dark:text-white">
              TodoApp
            </Link>
          </div>
          {isAuthenticated && (
            <button
              onClick={handleLogout}
              className="px-4 py-2 rounded-md bg-red-600 text-white font-medium hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500"
            >
              Logout
            </button>
          )}
        </div>
      </nav>
    </header>
  );
};