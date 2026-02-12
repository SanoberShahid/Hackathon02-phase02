// A mock API client to simulate backend interactions
import { Task } from '@/types';

let mockTasks: Task[] = [
  { id: 1, title: 'Follow the specs', completed: true },
  { id: 2, title: 'Build the UI', completed: false },
  { id: 3, title: 'Write tests', completed: false },
];
let nextId = 4;

const delay = (ms: number) => new Promise(res => setTimeout(res, ms));

export const apiClient = {
  getTasks: async (): Promise<Task[]> => {
    await delay(500);
    if (!localStorage.getItem('jwt_token')) throw new Error('Unauthorized');
    return [...mockTasks];
  },
  addTask: async (title: string): Promise<Task> => {
    await delay(500);
    if (!localStorage.getItem('jwt_token')) throw new Error('Unauthorized');
    const newTask = { id: nextId++, title, completed: false };
    mockTasks.push(newTask);
    return newTask;
  },
  updateTask: async (id: number, updates: Partial<Task>): Promise<Task> => {
    await delay(300);
    if (!localStorage.getItem('jwt_token')) throw new Error('Unauthorized');
    const task = mockTasks.find(t => t.id === id);
    if (!task) throw new Error('Task not found');
    Object.assign(task, updates);
    return { ...task };
  },
  deleteTask: async (id: number): Promise<void> => {
    await delay(300);
    if (!localStorage.getItem('jwt_token')) throw new Error('Unauthorized');
    mockTasks = mockTasks.filter(t => t.id !== id);
  },
};