'use client';
import { useState, useEffect, useCallback } from 'react';
import { Task } from '@/types';
import { apiClient } from '@/lib/apiClient';

export const useTasks = () => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = useCallback(async () => {
    setIsLoading(true);
    try {
      const data = await apiClient.getTasks();
      setTasks(data);
      setError(null);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch tasks.');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const addTask = async (title: string) => {
    const tempId = Date.now(); // Optimistic ID
    const optimisticTask: Task = { id: tempId, title, completed: false };
    setTasks(prev => [optimisticTask, ...prev]);
    try {
      const newTask = await apiClient.addTask(title);
      setTasks(prev => prev.map(t => t.id === tempId ? newTask : t));
    } catch {
      setError('Failed to add task.');
      setTasks(prev => prev.filter(t => t.id !== tempId)); // Rollback
    }
  };
  
  const updateTask = async (id: number, updates: Partial<Task>) => {
      const originalTasks = [...tasks];
      setTasks(prev => prev.map(t => t.id === id ? {...t, ...updates} : t)); // Optimistic update
      try {
        await apiClient.updateTask(id, updates);
      } catch {
        setError('Failed to update task.');
        setTasks(originalTasks); // Rollback
      }
  };

  const deleteTask = async (id: number) => {
      const originalTasks = [...tasks];
      setTasks(prev => prev.filter(t => t.id !== id)); // Optimistic update
      try {
        await apiClient.deleteTask(id);
      } catch {
        setError('Failed to delete task.');
        setTasks(originalTasks); // Rollback
      }
  };

  return { tasks, isLoading, error, fetchTasks, addTask, updateTask, deleteTask };
};