import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  BellIcon, 
  CalendarIcon, 
  AcademicCapIcon,
  ChartBarIcon
} from '@heroicons/react/24/outline';
import axios from 'axios';
import toast from 'react-hot-toast';

const StudentServices = () => {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState('notifications');
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState({
    notifications: [],
    events: [],
    marks: [],
    attendance: []
  });

  useEffect(() => {
    fetchData();
  }, [activeTab]);

  const fetchData = async () => {
    setLoading(true);
    try {
      let response;
      switch (activeTab) {
        case 'notifications':
          response = await axios.get('/notifications');
          setData(prev => ({ ...prev, notifications: response.data.notifications }));
          break;
        case 'events':
          response = await axios.get('/events');
          setData(prev => ({ ...prev, events: response.data.events }));
          break;
        case 'marks':
          response = await axios.get('/marks');
          setData(prev => ({ ...prev, marks: response.data.marks }));
          break;
        case 'attendance':
          response = await axios.get('/attendance');
          setData(prev => ({ ...prev, attendance: response.data.attendance }));
          break;
        default:
          break;
      }
    } catch (error) {
      toast.error('Failed to fetch data');
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleEventRegistration = async (eventId) => {
    try {
      await axios.post(`/events/${eventId}/register`);
      toast.success('Successfully registered for event!');
      fetchData();
    } catch (error) {
      toast.error('Failed to register for event');
    }
  };

  const tabs = [
    {
      id: 'notifications',
      name: 'Notifications',
      icon: BellIcon,
      description: 'View your notifications and announcements'
    },
    {
      id: 'events',
      name: 'Events',
      icon: CalendarIcon,
      description: 'Browse and register for upcoming events'
    },
    {
      id: 'marks',
      name: 'Marks',
      icon: AcademicCapIcon,
      description: 'View your academic performance'
    },
    {
      id: 'attendance',
      name: 'Attendance',
      icon: ChartBarIcon,
      description: 'Track your attendance records'
    }
  ];

  const renderContent = () => {
    if (loading) {
      return (
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      );
    }

    switch (activeTab) {
      case 'notifications':
        return (
          <div className="space-y-4">
            {data.notifications.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No notifications found</p>
            ) : (
              data.notifications.map((notification) => (
                <div key={notification.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="font-semibold text-gray-900">{notification.title}</h3>
                      <p className="text-gray-600 mt-1">{notification.message}</p>
                      <p className="text-sm text-gray-500 mt-2">
                        {new Date(notification.created_at).toLocaleDateString()}
                      </p>
                    </div>
                    {!notification.is_read && (
                      <span className="bg-blue-500 text-white text-xs px-2 py-1 rounded-full">
                        New
                      </span>
                    )}
                  </div>
                </div>
              ))
            )}
          </div>
        );

      case 'events':
        return (
          <div className="space-y-4">
            {data.events.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No events found</p>
            ) : (
              data.events.map((event) => (
                <div key={event.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="font-semibold text-gray-900">{event.title}</h3>
                      <p className="text-gray-600 mt-1">{event.description}</p>
                      <div className="flex items-center mt-2 text-sm text-gray-500">
                        <CalendarIcon className="h-4 w-4 mr-1" />
                        {new Date(event.event_date).toLocaleDateString()}
                      </div>
                      {event.location && (
                        <p className="text-sm text-gray-500 mt-1">📍 {event.location}</p>
                      )}
                    </div>
                    <button
                      onClick={() => handleEventRegistration(event.id)}
                      disabled={event.is_registered}
                      className={`px-4 py-2 rounded-md text-sm font-medium ${
                        event.is_registered
                          ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
                          : 'bg-primary-600 text-white hover:bg-primary-700'
                      }`}
                    >
                      {event.is_registered ? 'Registered' : 'Register'}
                    </button>
                  </div>
                </div>
              ))
            )}
          </div>
        );

      case 'marks':
        return (
          <div className="space-y-4">
            {data.marks.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No marks found</p>
            ) : (
              data.marks.map((mark) => (
                <div key={mark.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
                  <div className="flex justify-between items-center">
                    <div>
                      <h3 className="font-semibold text-gray-900">{mark.subject}</h3>
                      <p className="text-gray-600">{mark.exam_type}</p>
                      <p className="text-sm text-gray-500">
                        {mark.semester} - {mark.academic_year}
                      </p>
                    </div>
                    <div className="text-right">
                      <p className="text-2xl font-bold text-primary-600">
                        {mark.percentage}%
                      </p>
                      <p className="text-sm text-gray-500">
                        {mark.marks_obtained}/{mark.total_marks}
                      </p>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        );

      case 'attendance':
        return (
          <div className="space-y-4">
            {data.attendance.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No attendance records found</p>
            ) : (
              data.attendance.map((record) => (
                <div key={record.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
                  <div className="flex justify-between items-center">
                    <div>
                      <h3 className="font-semibold text-gray-900">{record.subject}</h3>
                      <p className="text-gray-600">{record.semester} - {record.academic_year}</p>
                      <p className="text-sm text-gray-500">
                        {new Date(record.date).toLocaleDateString()}
                      </p>
                    </div>
                    <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                      record.status === 'present' 
                        ? 'bg-green-100 text-green-800'
                        : record.status === 'absent'
                        ? 'bg-red-100 text-red-800'
                        : 'bg-yellow-100 text-yellow-800'
                    }`}>
                      {record.status}
                    </span>
                  </div>
                </div>
              ))
            )}
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div className="space-y-6">
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-2xl font-bold text-gray-900">Student Services</h1>
        <p className="text-gray-600 mt-2">
          Access your academic information and services
        </p>
      </div>

      {/* Tabs */}
      <div className="bg-white rounded-lg shadow">
        <div className="border-b border-gray-200">
          <nav className="-mb-px flex space-x-8 px-6">
            {tabs.map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`py-4 px-1 border-b-2 font-medium text-sm ${
                  activeTab === tab.id
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                <tab.icon className="h-5 w-5 inline mr-2" />
                {tab.name}
              </button>
            ))}
          </nav>
        </div>

        <div className="p-6">
          {renderContent()}
        </div>
      </div>
    </div>
  );
};

export default StudentServices; 