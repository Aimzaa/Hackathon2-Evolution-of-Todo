// API client for interacting with the backend
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

interface Todo {
  id: number;
  title: string;
  description?: string;
  completed: boolean;
  priority: number;
}

// Get all todos
export const getTodos = async (): Promise<Todo[]> => {
  const response = await fetch(API_BASE_URL + '/todos');
  if (!response.ok) {
    throw new Error('Failed to fetch todos');
  }
  return response.json();
};

// Create a new todo
export const createTodo = async (todoData: Omit<Todo, 'id'>): Promise<Todo> => {
  const response = await fetch(API_BASE_URL + '/todos', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(todoData),
  });
  if (!response.ok) {
    throw new Error('Failed to create todo');
  }
  return response.json();
};

// Update a todo
export const updateTodo = async (id: number, todoData: Partial<Todo>): Promise<Todo> => {
  const response = await fetch(API_BASE_URL + '/todos/' + id, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(todoData),
  });
  if (!response.ok) {
    throw new Error('Failed to update todo');
  }
  return response.json();
};

// Delete a todo
export const deleteTodo = async (id: number): Promise<void> => {
  const response = await fetch(API_BASE_URL + '/todos/' + id, {
    method: 'DELETE',
  });
  if (!response.ok) {
    throw new Error('Failed to delete todo');
  }
};