import React from 'react';

interface Todo {
  id: number;
  title: string;
  description?: string;
  completed: boolean;
  priority: number;
}

interface TodoItemProps {
  todo: Todo;
  onToggle: (id: number) => void;
  onDelete: (id: number) => void;
}

const TodoItem: React.FC<TodoItemProps> = ({ todo, onToggle, onDelete }) => {
  const priorityColors = {
    1: 'border-l-blue-300', // Low
    2: 'border-l-yellow-300', // Medium
    3: 'border-l-red-300', // High
  };

  return (
    <div className={`flex items-center justify-between p-4 mb-2 bg-white rounded shadow \${priorityColors[todo.priority as keyof typeof priorityColors] || 'border-l-gray-300'} border-l-4`}>
      <div className="flex items-center">
        <input
          type="checkbox"
          checked={todo.completed}
          onChange={() => onToggle(todo.id)}
          className="mr-3 h-5 w-5"
        />
        <div>
          <h3 className={`\${todo.completed ? 'line-through text-gray-500' : 'text-gray-800'} text-lg`}>
            {todo.title}
          </h3>
          {todo.description && (
            <p className={`\${todo.completed ? 'line-through' : ''} text-gray-600`}>
              {todo.description}
            </p>
          )}
        </div>
      </div>
      <button
        onClick={() => onDelete(todo.id)}
        className="px-3 py-1 bg-red-500 text-white rounded hover:bg-red-600 transition-colors"
      >
        Delete
      </button>
    </div>
  );
};

export default TodoItem;
