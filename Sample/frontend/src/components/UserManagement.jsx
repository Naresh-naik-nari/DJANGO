import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';

const UserManagement = () => {
  const { token } = useAuth();
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/users/', {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        const data = await response.json();
        setUsers(data.results || data);
      } else {
        setError('Failed to fetch users');
      }
    } catch (error) {
      setError('Network error');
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
      <div className="management-container">
        <div className="loading">Loading users...</div>
      </div>
    );
  }

  return (
    <div className="management-container">
      <div className="management-header">
        <h2>User Management</h2>
        <p>Manage all users in the system</p>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <div className="users-grid">
        {users.map((user) => (
          <div key={user.id} className="user-card">
            <div className="user-avatar">
              {user.first_name?.[0]}{user.last_name?.[0]}
            </div>
            <div className="user-info">
              <h3>{user.first_name} {user.last_name}</h3>
              <p className="user-email">{user.email}</p>
              <p className="user-username">@{user.username}</p>
              <span className={`user-role user-role-${user.role}`}>
                {getRoleDisplayName(user.role)}
              </span>
            </div>
            <div className="user-status">
              <span className={`status-badge ${user.is_active ? 'active' : 'inactive'}`}>
                {user.is_active ? 'Active' : 'Inactive'}
              </span>
            </div>
          </div>
        ))}
      </div>

      {users.length === 0 && !error && (
        <div className="empty-state">
          <h3>No users found</h3>
          <p>There are no users in the system yet.</p>
        </div>
      )}
    </div>
  );
};

export default UserManagement; 