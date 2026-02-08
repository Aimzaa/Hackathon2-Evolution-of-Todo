import React from 'react';
import TaskItem from './TaskItem';
import { Task } from '../types/task';

interface TaskListProps {
  tasks: Task[];
  onUpdateTask: (taskId: number, updateData: Partial<Task>) => void;
  onDeleteTask: (taskId: number) => void;
}

const TaskList: React.FC<TaskListProps> = ({ tasks, onUpdateTask, onDeleteTask }) => {
  // Group tasks by status for better organization
  const pendingTasks = tasks.filter(task => task.status === 'pending');
  const completedTasks = tasks.filter(task => task.status === 'completed');
  const archivedTasks = tasks.filter(task => task.status === 'archived');

  const handleStatusToggle = (task: Task) => {
    const newStatus = task.status === 'completed' ? 'pending' : 'completed';
    onUpdateTask(task.id, { status: newStatus });
  };

  return (
    <div className="space-y-4">
      {pendingTasks.length > 0 && (
        <div>
          <h3 className="text-lg font-medium text-gray-800 mb-2">Pending Tasks</h3>
          {pendingTasks.map(task => (
            <TaskItem
              key={task.id}
              task={task}
              onToggleStatus={handleStatusToggle}
              onDelete={onDeleteTask}
            />
          ))}
        </div>
      )}

      {completedTasks.length > 0 && (
        <div>
          <h3 className="text-lg font-medium text-gray-800 mb-2">Completed Tasks</h3>
          {completedTasks.map(task => (
            <TaskItem
              key={task.id}
              task={task}
              onToggleStatus={handleStatusToggle}
              onDelete={onDeleteTask}
            />
          ))}
        </div>
      )}

      {archivedTasks.length > 0 && (
        <div>
          <h3 className="text-lg font-medium text-gray-800 mb-2">Archived Tasks</h3>
          {archivedTasks.map(task => (
            <TaskItem
              key={task.id}
              task={task}
              onToggleStatus={handleStatusToggle}
              onDelete={onDeleteTask}
            />
          ))}
        </div>
      )}

      {tasks.length === 0 && (
        <div className="text-center py-8">
          <p className="text-gray-500 text-lg">No tasks yet. Add one above!</p>
        </div>
      )}
    </div>
  );
};

export default TaskList;