'use client';

import { User } from "lucide-react";
import { useEffect, useState } from "react";

export function MembersPage() {
  const [leadership, setLeadership] = useState<any[]>([]);
  const [members, setMembers] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const [leadershipRes, membersRes] = await Promise.all([
          fetch('/data/leadership.json'),
          fetch('/data/members.json'),
        ]);

        if (leadershipRes.ok && membersRes.ok) {
          const leadershipData = await leadershipRes.json();
          const membersData = await membersRes.json();
          setLeadership(leadershipData);
          setMembers(membersData);
        }
      } catch (error) {
        console.error('Erro ao carregar dados:', error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  if (loading) return <div className="py-16 text-center">Carregando...</div>;

  return (
    <div className="py-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-16">
          <h1 className="text-4xl sm:text-5xl font-bold mb-4">
            Nossa Equipe
          </h1>
          <p className="text-xl text-gray-400 max-w-3xl mx-auto">
            Conheça os membros dedicados que fazem a Overload
            acontecer.
          </p>
        </div>

        {/* Leadership - 2 cards centered */}
        <div className="mb-16">
          <h2 className="text-3xl font-bold text-center mb-12">
            Liderança
          </h2>
          <div className="flex justify-center gap-8 flex-wrap">
            {leadership.map((member) => (
              <div
                key={member.id}
                className="bg-gray-800 rounded-xl overflow-hidden w-64"
              >
                {/* Image */}
                <div className="h-64 bg-gradient-to-br from-blue-900 to-purple-900 flex items-center justify-center">
                  {member.image ? (
                    <img
                      src={member.image}
                      alt={member.name}
                      className="w-full h-full object-cover"
                    />
                  ) : (
                    <User size={80} className="text-gray-400" />
                  )}
                </div>
                {/* Info */}
                <div className="p-6 text-center">
                  <h3 className="text-xl font-bold mb-1">
                    {member.name}
                  </h3>
                  <p className="text-gray-400">{member.role}</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* General Members - 3 per row */}
        <div>
          <h2 className="text-3xl font-bold text-center mb-12">
            Membros
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 justify-items-center">
            {members.map((member) => (
              <div
                key={member.id}
                className="bg-gray-800 rounded-xl overflow-hidden w-64"
              >
                {/* Image */}
                <div className="h-64 bg-gradient-to-br from-blue-900 to-purple-900 flex items-center justify-center">
                  {member.image ? (
                    <img
                      src={member.image}
                      alt={member.name}
                      className="w-full h-full object-cover"
                    />
                  ) : (
                    <User size={80} className="text-gray-400" />
                  )}
                </div>
                {/* Info */}
                <div className="p-6 text-center">
                  <h3 className="text-xl font-bold mb-1">
                    {member.name}
                  </h3>
                  <p className="text-gray-400">{member.role}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}