import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';

const StudentManagement = () => {
  const { token } = useAuth();
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchStudents();
  }, []);

  const fetchStudents = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/students/list/', {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        const data = await response.json();
        setStudents(data.results || data);
      } else {
        setError('Failed to fetch students');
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
        <div className="loading">Loading students...</div>
      </div>
    );
  }

  return (
    <div className="management-container">
      <div className="management-header">
        <h2>Student Management</h2>
        <p>View and manage student information</p>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <div className="students-grid">
        {students.map((student) => (
          <div key={student.id} className="student-card">
            <div className="student-avatar">
              {student.user.first_name?.[0]}{student.user.last_name?.[0]}
            </div>
            <div className="student-info">
              <h3>{student.user.first_name} {student.user.last_name}</h3>
              <p className="student-email">{student.user.email}</p>
              <p className="student-id">ID: {student.student_id}</p>
              <p className="student-grade">Grade: {student.grade_level}</p>
              {student.parent_name && (
                <p className="student-parent">Parent: {student.parent_name}</p>
              )}
            </div>
            <div className="student-status">
              <span className={`status-badge ${student.user.is_active ? 'active' : 'inactive'}`}>
                {student.user.is_active ? 'Active' : 'Inactive'}
              </span>
            </div>
          </div>
        ))}
      </div>

      {students.length === 0 && !error && (
        <div className="empty-state">
          <h3>No students found</h3>
          <p>There are no students in the system yet.</p>
        </div>
      )}
    </div>
  );
};

export default StudentManagement; 