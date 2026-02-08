import React from 'react';

const TodoItem = ({ todo, onToggle, onDelete }) => {
  const getStatusColor = (status) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800';
      case 'pending':
        return 'bg-yellow-100 text-yellow-800';
      case 'archived':
        return 'bg-gray-100 text-gray-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high':
        return 'bg-red-100 text-red-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      case 'low':
        return 'bg-green-100 text-green-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="border rounded-lg p-4 mb-2 flex items-center justify-between bg-white shadow-sm">
      <div className="flex items-center space-x-3">
        <input
          type="checkbox"
          checked={todo.status === 'completed'}
          onChange={() => onToggle(todo.id)}
          className="h-5 w-5 text-blue-600 rounded focus:ring-blue-500"
        />
        <div>
          <h3 className={`font-medium ${todo.status === 'completed' ? 'line-through text-gray-500' : 'text-gray-800'}`}>
            {todo.title}
          </h3>
          {todo.description && (
            <p className="text-sm text-gray-600 mt-1">{todo.description}</p>
          )}
          <div className="flex space-x-2 mt-2">
            <span className={`text-xs px-2 py-1 rounded-full ${getStatusColor(todo.status)}`}>
              {todo.status}
            </span>
            <span className={`text-xs px-2 py-1 rounded-full ${getPriorityColor(todo.priority)}`}>
              {todo.priority}
            </span>
          </div>
        </div>
      </div>
      <button
        onClick={() => onDelete(todo.id)}
        className="text-red-500 hover:text-red-700 ml-4"
      >
        Delete
      </button>
    </div>
  );
};

export default TodoItem;