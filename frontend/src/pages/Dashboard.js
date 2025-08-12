import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  AcademicCapIcon, 
  ChatBubbleLeftRightIcon, 
  SparklesIcon, 
  UserGroupIcon 
} from '@heroicons/react/24/outline';
import axios from 'axios';

const Dashboard = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState({
    totalMessages: 0,
    totalEvents: 0,
    totalNotifications: 0
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const { data } = await axios.get('/dashboard');
        setStats(data);
      } catch (err) {
        // Silent fail; keep defaults
      }
    };
    fetchStats();
  }, []);

  const quickActions = [
    {
      name: 'AI Chatbot',
      description: 'Chat with our AI assistant',
      icon: ChatBubbleLeftRightIcon,
      href: '/chatbot',
      color: 'bg-blue-500'
    },
    {
      name: 'AI Services',
      description: 'Generate notes, quizzes, and more',
      icon: SparklesIcon,
      href: '/ai-services',
      color: 'bg-purple-500'
    },
    {
      name: 'Student Services',
      description: 'View notifications, events, and marks',
      icon: AcademicCapIcon,
      href: '/student-services',
      color: 'bg-green-500'
    }
  ];

  if (user?.role === 'admin') {
    quickActions.push({
      name: 'Admin Panel',
      description: 'Manage users and content',
      icon: UserGroupIcon,
      href: '/admin',
      color: 'bg-red-500'
    });
  }

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-2xl font-bold text-gray-900">
          Welcome back, {user?.first_name}!
        </h1>
        <p className="text-gray-600 mt-2">
          Here's what's happening with your SmartEdu AI account.
        </p>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {quickActions.map((action) => (
          <div
            key={action.name}
            className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition-shadow cursor-pointer"
            onClick={() => window.location.href = action.href}
          >
            <div className="flex items-center">
              <div className={`p-3 rounded-lg ${action.color}`}>
                <action.icon className="h-6 w-6 text-white" />
              </div>
              <div className="ml-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  {action.name}
                </h3>
                <p className="text-gray-600">{action.description}</p>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-blue-500">
              <ChatBubbleLeftRightIcon className="h-6 w-6 text-white" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Total Messages</p>
              <p className="text-2xl font-semibold text-gray-900">{stats.totalMessages}</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-green-500">
              <AcademicCapIcon className="h-6 w-6 text-white" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Active Events</p>
              <p className="text-2xl font-semibold text-gray-900">{stats.totalEvents}</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="p-3 rounded-lg bg-purple-500">
              <SparklesIcon className="h-6 w-6 text-white" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Notifications</p>
              <p className="text-2xl font-semibold text-gray-900">{stats.totalNotifications}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard; 