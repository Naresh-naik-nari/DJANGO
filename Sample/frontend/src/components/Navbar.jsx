import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const Navbar = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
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

  if (!user) {
    return (
      <nav className="navbar">
        <div className="navbar-brand">
          <Link to="/" className="navbar-logo">
            School Management System
          </Link>
        </div>
        <div className="navbar-menu">
          <Link to="/login" className="navbar-item">Login</Link>
          <Link to="/register" className="navbar-item">Register</Link>
        </div>
      </nav>
    );
  }

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <Link to="/dashboard" className="navbar-logo">
          School Management System
        </Link>
      </div>
      
      <div className="navbar-menu">
        <Link to="/dashboard" className="navbar-item">Dashboard</Link>
        
        {user.role === 'admin' && (
          <>
            <Link to="/users" className="navbar-item">Users</Link>
            <Link to="/students" className="navbar-item">Students</Link>
            <Link to="/teachers" className="navbar-item">Teachers</Link>
          </>
        )}
        
        {(user.role === 'admin' || user.role === 'teacher') && (
          <Link to="/students" className="navbar-item">Students</Link>
        )}
        
        <Link to="/profile" className="navbar-item">Profile</Link>
      </div>
      
      <div className="navbar-user">
        <div className="user-info">
          <span className="user-name">{user.first_name} {user.last_name}</span>
          <span className="user-role">{getRoleDisplayName(user.role)}</span>
        </div>
        <button onClick={handleLogout} className="logout-btn">
          Logout
        </button>
      </div>
    </nav>
  );
};

export default Navbar; 