import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import {
  LayoutDashboard,
  User,
  LogOut,
  TrendingUp,
  Users,
  Activity,
  Clock,
} from 'lucide-react';

const Dashboard: React.FC = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const handleProfile = () => {
    navigate('/me');
  };

  const stats = [
    { label: 'Total Usuarios', value: '1,234', icon: Users, color: 'from-blue-500 to-blue-600' },
    { label: 'Actividad', value: '89%', icon: Activity, color: 'from-emerald-500 to-emerald-600' },
    { label: 'Crecimiento', value: '+12%', icon: TrendingUp, color: 'from-amber-500 to-amber-600' },
    { label: 'Tiempo Activo', value: '24h', icon: Clock, color: 'from-rose-500 to-rose-600' },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <nav className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-3">
              <div className="bg-gradient-to-br from-blue-500 to-blue-600 p-2 rounded-lg">
                <LayoutDashboard className="w-6 h-6 text-white" />
              </div>
              <h1 className="text-xl font-bold text-gray-800">Dashboard</h1>
            </div>

            <div className="flex items-center gap-4">
              <div className="text-right hidden sm:block">
                <p className="text-sm font-medium text-gray-800">{user?.name}</p>
                <p className="text-xs text-gray-500">{user?.email}</p>
              </div>

              <button
                onClick={handleProfile}
                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                title="Ver perfil"
              >
                <User className="w-5 h-5 text-gray-600" />
              </button>

              <button
                onClick={handleLogout}
                className="p-2 hover:bg-red-50 rounded-lg transition-colors text-red-600"
                title="Cerrar sesión"
              >
                <LogOut className="w-5 h-5" />
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-2">
            Bienvenido, {user?.name}
          </h2>
          <p className="text-gray-600">
            Aquí está el resumen de tu actividad
          </p>
        </div>



        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

        </div>
      </main>
    </div>
  );
};

export default Dashboard;
