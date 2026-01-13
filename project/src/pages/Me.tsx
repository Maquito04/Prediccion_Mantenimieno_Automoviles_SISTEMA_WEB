import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import { User, Mail, Calendar, Shield } from 'lucide-react';

const Me: React.FC = () => {
  const { user } = useAuth();

  if (!user) return null;

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 py-8 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
          <div className="bg-gradient-to-r from-blue-500 to-blue-600 h-32 relative">
            <div className="absolute -bottom-16 left-8">
              <div className="bg-white p-2 rounded-full shadow-lg">
                <div className="bg-gradient-to-br from-blue-400 to-blue-600 w-28 h-28 rounded-full flex items-center justify-center">
                  <User className="w-14 h-14 text-white" />
                </div>
              </div>
            </div>
          </div>

          <div className="pt-20 pb-8 px-8">
            <div className="mb-8">
              <h1 className="text-3xl font-bold text-gray-800 mb-1">{user.name}</h1>
              <p className="text-gray-500">Perfil de usuario</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-xl p-6 border border-emerald-200">
                <div className="flex items-center gap-3 mb-3">
                  <div className="bg-emerald-500 p-2 rounded-lg">
                    <Mail className="w-5 h-5 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-700">Email</h3>
                </div>
                <p className="text-gray-800 text-lg ml-11 break-all">{user.email}</p>
              </div>

              <div className="bg-gradient-to-br from-amber-50 to-amber-100 rounded-xl p-6 border border-amber-200">
                <div className="flex items-center gap-3 mb-3">
                  <div className="bg-amber-500 p-2 rounded-lg">
                    <Shield className="w-5 h-5 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-700">ID de Usuario</h3>
                </div>
                <p className="text-gray-800 text-sm ml-11 font-mono">{user.id}</p>
              </div>

              <div className="bg-gradient-to-br from-rose-50 to-rose-100 rounded-xl p-6 border border-rose-200">
                <div className="flex items-center gap-3 mb-3">
                  <div className="bg-rose-500 p-2 rounded-lg">
                    <Calendar className="w-5 h-5 text-white" />
                  </div>
                  <h3 className="font-semibold text-gray-700">Estado</h3>
                </div>
                <p className="text-gray-800 text-lg ml-11">Activo</p>
              </div>
            </div>


          </div>
        </div>
      </div>
    </div>
  );
};

export default Me;
