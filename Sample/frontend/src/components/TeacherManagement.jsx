import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';

const TeacherManagement = () => {
  const { token } = useAuth();
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchTeachers();
  }, []);

  const fetchTeachers = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/teachers/list/', {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        const data = await response.json();
        setTeachers(data.results || data);
      } else {
        setError('Failed to fetch teachers');
      }
    } catch (error) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="management-container">
        <div className="loading">Loading teachers...</div>
      </div>
    );
  }

  return (
    <div className="management-container">
      <div className="management-header">
        <h2>Teacher Management</h2>
        <p>View and manage teacher information</p>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <div className="teachers-grid">
        {teachers.map((teacher) => (
          <div key={teacher.id} className="teacher-card">
            <div className="teacher-avatar">
              {teacher.user.first_name?.[0]}{teacher.user.last_name?.[0]}
            </div>
            <div className="teacher-info">
              <h3>{teacher.user.first_name} {teacher.user.last_name}</h3>
              <p className="teacher-email">{teacher.user.email}</p>
              <p className="teacher-id">ID: {teacher.teacher_id}</p>
              <p className="teacher-department">Department: {teacher.department}</p>
              {teacher.qualification && (
                <p className="teacher-qualification">Qualification: {teacher.qualification}</p>
              )}
              {teacher.specialization && (
                <p className="teacher-specialization">Specialization: {teacher.specialization}</p>
              )}
            </div>
            <div className="teacher-status">
              <span className={`status-badge ${teacher.user.is_active ? 'active' : 'inactive'}`}>
                {teacher.user.is_active ? 'Active' : 'Inactive'}
              </span>
            </div>
          </div>
        ))}
      </div>

      {teachers.length === 0 && !error && (
        <div className="empty-state">
          <h3>No teachers found</h3>
          <p>There are no teachers in the system yet.</p>
        </div>
      )}
    </div>
  );
};

export default TeacherManagement; 