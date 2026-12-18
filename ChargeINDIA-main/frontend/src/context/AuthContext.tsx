import React, { createContext, useContext, useState } from 'react';
import { User } from '../types';

interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  token: string | null;
  login: (token: string | null, userData: User) => void;
  logout: () => void;
  updateUser: (updatedUser: Partial<User>) => void;
  addXp: (amount: number) => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

function loadInitialUser(): User | null {
  try {
    const savedToken = localStorage.getItem('chargeindia_token');
    const savedUser = localStorage.getItem('chargeindia_user');
    if (savedToken === 'demo-token') {
      localStorage.removeItem('chargeindia_token');
      localStorage.removeItem('chargeindia_user');
      return null;
    }
    if (!savedUser) return null;
    const parsed = JSON.parse(savedUser) as User;
    if (parsed?.id === 'usr-01' && parsed?.name === 'Rahul Sharma') {
      localStorage.removeItem('chargeindia_user');
      return null;
    }
    return parsed;
  } catch {
    return null;
  }
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(loadInitialUser);
  const [token, setToken] = useState<string | null>(() => {
    const saved = localStorage.getItem('chargeindia_token');
    return saved && saved !== 'demo-token' ? saved : null;
  });

  const login = (newToken: string | null, userData: User) => {
    setToken(newToken);
    setUser(userData);
    if (newToken) {
      localStorage.setItem('chargeindia_token', newToken);
    } else {
      localStorage.removeItem('chargeindia_token');
    }
    localStorage.setItem('chargeindia_user', JSON.stringify(userData));
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem('chargeindia_token');
    localStorage.removeItem('chargeindia_user');
  };

  const updateUser = (updated: Partial<User>) => {
    if (!user) return;
    const newUserData = { ...user, ...updated };
    setUser(newUserData);
    localStorage.setItem('chargeindia_user', JSON.stringify(newUserData));
  };

  const addXp = (amount: number) => {
    if (!user) return;
    const newXp = user.xp + amount;
    const newLevel = Math.floor(newXp / 300) + 1;
    let newRank = user.rankTitle;
    if (newXp >= 1500) newRank = 'Kilowatt King';
    else if (newXp >= 1000) newRank = 'Highway Hero';
    else if (newXp >= 500) newRank = 'Volt Pioneer';
    else if (newXp >= 200) newRank = 'Charger Scout';

    updateUser({ xp: newXp, level: newLevel, rankTitle: newRank });
  };

  return (
    <AuthContext.Provider
      value={{ user, isAuthenticated: !!user, token, login, logout, updateUser, addXp }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within an AuthProvider');
  return context;
};
