import React, { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext();

const DEMO_USER = {
  name: 'Dr. Elena Vance',
  email: 'elena.vance@agrosense.ai',
  role: 'Senior Agricultural Pathologist',
  institution: 'Global Agro-Bioscience Institute',
  avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=200&q=80',
  isLoggedIn: true
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem('agrosense_user');
    if (saved) {
      try {
        return JSON.parse(saved);
      } catch (e) {
        return DEMO_USER;
      }
    }
    return DEMO_USER;
  });

  const [isAuthModalOpen, setIsAuthModalOpen] = useState(false);

  useEffect(() => {
    if (user) {
      localStorage.setItem('agrosense_user', JSON.stringify(user));
    } else {
      localStorage.removeItem('agrosense_user');
    }
  }, [user]);

  const login = (email, password) => {
    const newUser = {
      name: email.split('@')[0] || 'Agronomist',
      email: email,
      role: 'Registered Researcher',
      institution: 'Agricultural Cooperative',
      avatar: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=200&q=80',
      isLoggedIn: true
    };
    setUser(newUser);
    setIsAuthModalOpen(false);
    return true;
  };

  const loginOAuth = (provider) => {
    const providerNames = {
      google: 'Google Enterprise Workspace',
      microsoft: 'Microsoft Azure Agri-Cloud',
      apple: 'Apple Agri ID'
    };
    const newUser = {
      name: `Agronomist (${provider})`,
      email: `user.${provider}@agrosense.org`,
      role: 'Field Researcher',
      institution: providerNames[provider] || 'Enterprise Agri Partner',
      avatar: 'https://images.unsplash.com/photo-1570295999919-56ceb5ecca61?auto=format&fit=crop&w=200&q=80',
      isLoggedIn: true
    };
    setUser(newUser);
    setIsAuthModalOpen(false);
  };

  const demoLogin = () => {
    setUser(DEMO_USER);
    setIsAuthModalOpen(false);
  };

  const logout = () => {
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthModalOpen,
        openAuthModal: () => setIsAuthModalOpen(true),
        closeAuthModal: () => setIsAuthModalOpen(false),
        login,
        loginOAuth,
        demoLogin,
        logout
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
