import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';

const Dashboard = () => {
  const { user, token } = useAuth();
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/dashboard/', {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data);
      }
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getRoleDisplayName = (role) => {
    switch (role) {
      case 'admin':
        return 'Administrator';
      case 'teacher':
        return 'Teacher';
      case 'student':
        return 'Student';
      default:
        return role;
    }
  };

  if (loading) {
    return (
      <div className="dashboard-container">
        <div className="loading">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h1>Welcome, {user.first_name} {user.last_name}</h1>
        <p className="role-badge">{getRoleDisplayName(user.role)}</p>
      </div>

      {user.role === 'admin' && dashboardData && (
        <div className="dashboard-content">
          <div className="stats-grid">
            <div className="stat-card">
              <h3>Total Users</h3>
              <p className="stat-number">{dashboardData.total_users}</p>
            </div>
            <div className="stat-card">
              <h3>Total Students</h3>
              <p className="stat-number">{dashboardData.total_students}</p>
            </div>
            <div className="stat-card">
              <h3>Total Teachers</h3>
              <p className="stat-number">{dashboardData.total_teachers}</p>
            </div>
          </div>

          <div className="recent-section">
            <h2>Recent Users</h2>
            <div className="recent-list">
              {Array.isArray(dashboardData.recent_users) ? (
                dashboardData.recent_users.map((user) => (
                  <div key={user.id} className="recent-item">
                    <div className="user-info">
                      <span className="user-name">{user.first_name} {user.last_name}</span>
                      <span className="user-email">{user.email}</span>
                    </div>
                    <span className="user-role">{getRoleDisplayName(user.role)}</span>
                  </div>
                ))
              ) : (
                <p>No recent users data available</p>
              )}
            </div>
          </div>
        </div>
      )}

      {user.role === 'teacher' && dashboardData && (
        <div className="dashboard-content">
          <div className="stats-grid">
            <div className="stat-card">
              <h3>Total Students</h3>
              <p className="stat-number">{dashboardData.total_students}</p>
            </div>
          </div>

          <div className="recent-section">
            <h2>Recent Students</h2>
            <div className="recent-list">
              {Array.isArray(dashboardData.recent_students) ? (
                dashboardData.recent_students.map((student) => (
                  <div key={student.id} className="recent-item">
                    <div className="user-info">
                      <span className="user-name">
                        {student.user?.first_name} {student.user?.last_name}
                      </span>
                      <span className="user-email">{student.user?.email}</span>
                    </div>
                    <span className="student-grade">Grade {student.grade_level}</span>
                  </div>
                ))
              ) : (
                <p>No recent students data available</p>
              )}
            </div>
          </div>
        </div>
      )}

      {user.role === 'student' && dashboardData && (
        <div className="dashboard-content">
          <div className="student-profile">
            <h2>Student Profile</h2>
            {dashboardData.student_profile ? (
              <div className="profile-card">
                <div className="profile-info">
                  <h3>Personal Information</h3>
                  <p><strong>Student ID:</strong> {dashboardData.student_profile.student_id}</p>
                  <p><strong>Grade Level:</strong> {dashboardData.student_profile.grade_level}</p>
                  <p><strong>Enrollment Date:</strong> {new Date(dashboardData.student_profile.enrollment_date).toLocaleDateString()}</p>
                  {dashboardData.student_profile.parent_name && (
                    <p><strong>Parent:</strong> {dashboardData.student_profile.parent_name}</p>
                  )}
                  {dashboardData.student_profile.parent_phone && (
                    <p><strong>Parent Phone:</strong> {dashboardData.student_profile.parent_phone}</p>
                  )}
                </div>
              </div>
            ) : (
              <div className="no-profile">
                <p>Student profile not found. Please contact an administrator.</p>
              </div>
            )}
          </div>
        </div>
      )}

      <div className="quick-actions">
        <h2>Quick Actions</h2>
        <div className="actions-grid">
          {user.role === 'admin' && (
            <>
              <button className="action-btn" onClick={() => window.location.href = '/users'}>
                Manage Users
              </button>
              <button className="action-btn" onClick={() => window.location.href = '/students'}>
                Manage Students
              </button>
              <button className="action-btn" onClick={() => window.location.href = '/teachers'}>
                Manage Teachers
              </button>
            </>
          )}
          
          {(user.role === 'admin' || user.role === 'teacher') && (
            <button className="action-btn" onClick={() => window.location.href = '/students'}>
              View Students
            </button>
          )}
          
          <button className="action-btn" onClick={() => window.location.href = '/profile'}>
            Edit Profile
          </button>
        </div>
      </div>
    </div>
  );
};

export default Dashboard; 