import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  DocumentTextIcon, 
  QuestionMarkCircleIcon, 
  AcademicCapIcon,
  DocumentMagnifyingGlassIcon
} from '@heroicons/react/24/outline';
import axios from 'axios';
import toast from 'react-hot-toast';

const AIServices = () => {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState('notes');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');

  const [formData, setFormData] = useState({
    content: '',
    file: null,
    numQuestions: 5,
    subject: 'general'
  });

  const handleFileChange = (e) => {
    setFormData({
      ...formData,
      file: e.target.files[0]
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult('');

    try {
      let response;
      const formDataToSend = new FormData();

      if (formData.file) {
        formDataToSend.append('file', formData.file);
      } else if (formData.content) {
        formDataToSend.append('content', formData.content);
      }

      switch (activeTab) {
        case 'notes':
          response = await axios.post('/ai/notes', formDataToSend);
          setResult(response.data.notes);
          break;
        case 'quiz':
          response = await axios.post('/ai/quiz', formDataToSend);
          setResult(JSON.stringify(response.data.questions, null, 2));
          break;
        case 'qa':
          response = await axios.post('/ai/qa', {
            question: formData.content,
            subject: formData.subject
          });
          setResult(response.data.answer);
          break;
        case 'syllabus':
          response = await axios.post('/ai/syllabus', formDataToSend);
          setResult(response.data.summary);
          break;
        default:
          break;
      }

      toast.success('AI service completed successfully!');
    } catch (error) {
      toast.error('Failed to process request');
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  const tabs = [
    {
      id: 'notes',
      name: 'Notes Generator',
      icon: DocumentTextIcon,
      description: 'Generate comprehensive notes from content'
    },
    {
      id: 'quiz',
      name: 'Quiz Generator',
      icon: QuestionMarkCircleIcon,
      description: 'Create quiz questions from content'
    },
    {
      id: 'qa',
      name: 'Academic Q&A',
      icon: AcademicCapIcon,
      description: 'Ask academic questions'
    },
    {
      id: 'syllabus',
      name: 'Syllabus Summarizer',
      icon: DocumentMagnifyingGlassIcon,
      description: 'Summarize syllabus content'
    }
  ];

  return (
    <div className="space-y-6">
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-2xl font-bold text-gray-900">AI Services</h1>
        <p className="text-gray-600 mt-2">
          Leverage AI to enhance your learning experience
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
          {/* Tab content */}
          <div className="space-y-4">
            <div>
              <h3 className="text-lg font-medium text-gray-900">
                {tabs.find(tab => tab.id === activeTab)?.name}
              </h3>
              <p className="text-gray-600">
                {tabs.find(tab => tab.id === activeTab)?.description}
              </p>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              {activeTab === 'qa' ? (
                <div>
                  <label className="block text-sm font-medium text-gray-700">
                    Question
                  </label>
                  <textarea
                    value={formData.content}
                    onChange={(e) => setFormData({...formData, content: e.target.value})}
                    className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-primary-500 focus:border-primary-500"
                    rows="4"
                    placeholder="Ask your academic question..."
                    required
                  />
                  <div className="mt-2">
                    <label className="block text-sm font-medium text-gray-700">
                      Subject
                    </label>
                    <select
                      value={formData.subject}
                      onChange={(e) => setFormData({...formData, subject: e.target.value})}
                      className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-primary-500 focus:border-primary-500"
                    >
                      <option value="general">General</option>
                      <option value="mathematics">Mathematics</option>
                      <option value="science">Science</option>
                      <option value="history">History</option>
                      <option value="literature">Literature</option>
                    </select>
                  </div>
                </div>
              ) : (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-700">
                      Upload File (PDF, DOCX, TXT)
                    </label>
                    <input
                      type="file"
                      onChange={handleFileChange}
                      accept=".pdf,.docx,.doc,.txt"
                      className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-primary-500 focus:border-primary-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700">
                      Or paste content
                    </label>
                    <textarea
                      value={formData.content}
                      onChange={(e) => setFormData({...formData, content: e.target.value})}
                      className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-primary-500 focus:border-primary-500"
                      rows="6"
                      placeholder="Paste your content here..."
                    />
                  </div>
                </>
              )}

              {activeTab === 'quiz' && (
                <div>
                  <label className="block text-sm font-medium text-gray-700">
                    Number of Questions
                  </label>
                  <input
                    type="number"
                    min="1"
                    max="20"
                    value={formData.numQuestions}
                    onChange={(e) => setFormData({...formData, numQuestions: parseInt(e.target.value)})}
                    className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
              )}

              <button
                type="submit"
                disabled={loading || (!formData.content && !formData.file)}
                className="w-full bg-primary-600 text-white py-2 px-4 rounded-md hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? 'Processing...' : 'Generate'}
              </button>
            </form>

            {/* Result */}
            {result && (
              <div className="mt-6">
                <h4 className="text-lg font-medium text-gray-900 mb-2">Result</h4>
                <div className="bg-gray-50 rounded-lg p-4 border border-gray-200">
                  <pre className="whitespace-pre-wrap text-sm text-gray-700">{result}</pre>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default AIServices; 