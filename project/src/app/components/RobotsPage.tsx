'use client';

import { Cpu, Zap, Shield, Settings, Trophy } from "lucide-react";
import { useEffect, useState } from "react";

export function RobotsPage() {
  const [robots, setRobots] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const response = await fetch('/data/robots.json');
        if (response.ok) {
          const data = await response.json();
          setRobots(data);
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

  const getIcon = (category: string) => {
    switch (category) {
      case "Combate":
        return <Shield size={24} />;
      case "Velocidade":
        return <Zap size={24} />;
      case "Autônomo":
        return <Cpu size={24} />;
      default:
        return <Settings size={24} />;
    }
  };

  return (
    <div className="py-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-16">
          <h1 className="text-4xl sm:text-5xl font-bold mb-4">Nossos Robôs</h1>
          <p className="text-xl text-gray-400 max-w-3xl mx-auto">
            Conheça os robôs desenvolvidos pela nossa equipe, cada um projetado com tecnologia de ponta para suas respectivas categorias.
          </p>
        </div>

        {/* Robots Grid */}
        <div className="space-y-12">
          {robots.map((robot, index) => (
            <div
              key={robot.id}
              className={`bg-gray-800 rounded-xl overflow-hidden ${
                index % 2 === 0 ? "md:flex-row" : "md:flex-row-reverse"
              } flex flex-col md:flex`}
            >
              {/* Image Placeholder */}
              <div className="md:w-1/2 bg-gradient-to-br from-blue-900 to-purple-900 p-12 flex items-center justify-center">
                <div className="text-center">
                  <div className="w-32 h-32 mx-auto bg-gray-900 rounded-full flex items-center justify-center mb-4">
                    {getIcon(robot.category)}
                  </div>
                  <div className="text-6xl font-bold text-gray-700">{robot.name}</div>
                </div>
              </div>

              {/* Content */}
              <div className="md:w-1/2 p-8">
                <div className="flex items-center gap-3 mb-4">
                  <span className="px-3 py-1 bg-blue-600 rounded-full text-sm">
                    {robot.category}
                  </span>
                  <span className="text-gray-400 text-sm">{robot.year}</span>
                </div>

                <h2 className="text-3xl font-bold mb-4">{robot.name}</h2>
                <p className="text-gray-400 mb-6">{robot.description}</p>

                <div className="mb-6">
                  <h3 className="text-lg font-semibold mb-3">Especificações</h3>
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <div className="text-sm text-gray-400">Peso</div>
                      <div className="font-semibold">{robot.weight}</div>
                    </div>
                    <div>
                      <div className="text-sm text-gray-400">Ano</div>
                      <div className="font-semibold">{robot.year}</div>
                    </div>
                  </div>
                </div>

                <div className="mb-6">
                  <h3 className="text-lg font-semibold mb-3">Características</h3>
                  <ul className="space-y-2">
                    {robot.features.map((feature: string, idx: number) => (
                      <li key={idx} className="flex items-start gap-2">
                        <span className="text-blue-500 mt-1">•</span>
                        <span className="text-gray-300">{feature}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div>
                  <h3 className="text-lg font-semibold mb-3">Conquistas</h3>
                  <div className="space-y-2">
                    {robot.achievements.map((achievement: string, idx: number) => (
                      <div key={idx} className="flex items-center gap-2">
                        <Trophy size={16} className="text-yellow-500" />
                        <span className="text-gray-300 text-sm">{achievement}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}