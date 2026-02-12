'use client';
import { useEffect, useState, useMemo } from 'react';
import { useRouter } from 'next/navigation';
import { getAuthToken, removeAuthToken } from '@/lib/auth';
import { useTasks } from '@/hooks/useTasks';
import { Header } from '@/components/Header';
import { TaskForm } from '@/components/TaskForm';
import { TaskList } from '@/components/TaskList';
import { LoadingSpinner } from '@/components/LoadingSpinner';
import { NotificationToast } from '@/components/NotificationToast'; // Not fully implemented yet

type FilterType = 'all' | 'active' | 'completed';

export default function DashboardPage() {
  const router = useRouter();
  const { tasks, isLoading, error, addTask, updateTask, deleteTask, fetchTasks } = useTasks();
  const [filter, setFilter] = useState<FilterType>('all');

  useEffect(() => {
    if (!getAuthToken()) {
      router.replace('/login');
    }
  }, [router]);

  const filteredTasks = useMemo(() => {
    if (filter === 'active') return tasks.filter(task => !task.completed);
    if (filter === 'completed') return tasks.filter(task => task.completed);
    return tasks;
  }, [tasks, filter]);

  const handleLogout = () => {
    removeAuthToken();
    router.replace('/login');
  };

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-gray-100 p-4">
      <Header />
      <div className="max-w-2xl mx-auto py-8">
        <h1 className="text-4xl font-extrabold text-center mb-8">Your Tasks</h1>
        
        <TaskForm onAddTask={addTask} />

        <div className="flex justify-center mb-6 space-x-4">
          <button
            onClick={() => setFilter('all')}
            className={`px-4 py-2 rounded-lg font-semibold ${filter === 'all' ? 'bg-blue-600 text-white' : 'bg-gray-200 dark:bg-gray-700 text-gray-800 dark:text-gray-200'}`}
          >
            All
          </button>
          <button
            onClick={() => setFilter('active')}
            className={`px-4 py-2 rounded-lg font-semibold ${filter === 'active' ? 'bg-blue-600 text-white' : 'bg-gray-200 dark:bg-gray-700 text-gray-800 dark:text-gray-200'}`}
          >
            Active
          </button>
          <button
            onClick={() => setFilter('completed')}
            className={`px-4 py-2 rounded-lg font-semibold ${filter === 'completed' ? 'bg-blue-600 text-white' : 'bg-gray-200 dark:bg-gray-700 text-gray-800 dark:text-gray-200'}`}
          >
            Completed
          </button>
        </div>

        {isLoading && <LoadingSpinner />}
        {error && <p className="text-red-500 text-center mb-4">{error}</p>}
        
        {!isLoading && !error && (
          tasks.length === 0 ? (
            <p className="text-center text-gray-500 dark:text-gray-400 text-lg mt-10">No tasks yet. Add one above!</p>
          ) : filteredTasks.length === 0 ? (
            <p className="text-center text-gray-500 dark:text-gray-400 text-lg mt-10">No tasks match this filter.</p>
          ) : (
            <TaskList tasks={filteredTasks} onUpdate={updateTask} onDelete={deleteTask} />
          )
        )}

        {/* <NotificationToast /> */}
      </div>
    </div>
  );
}