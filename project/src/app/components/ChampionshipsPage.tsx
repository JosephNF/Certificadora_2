'use client';

import { Calendar, MapPin, Trophy, Users } from "lucide-react";
import { useEffect, useState } from "react";

export function ChampionshipsPage() {
  const [upcomingEvents, setUpcomingEvents] = useState<any[]>([]);
  const [news, setNews] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const [eventsRes, newsRes] = await Promise.all([
          fetch('/data/upcomingEvents.json'),
          fetch('/data/news.json'),
        ]);

        if (eventsRes.ok && newsRes.ok) {
          const eventsData = await eventsRes.json();
          const newsData = await newsRes.json();
          setUpcomingEvents(eventsData);
          setNews(newsData);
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
          <h1 className="text-4xl sm:text-5xl font-bold mb-4">Campeonatos e Notícias</h1>
          <p className="text-xl text-gray-400 max-w-3xl mx-auto">
            Acompanhe nossas próximas competições e fique por dentro das últimas novidades da equipe.
          </p>
        </div>

        {/* Upcoming Championships */}
        <section className="mb-20">
          <h2 className="text-3xl font-bold mb-8 flex items-center gap-3">
            <Calendar className="text-blue-500" />
            Próximos Campeonatos
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {upcomingEvents.map((event) => (
              <div key={event.id} className="bg-gray-800 rounded-xl p-6 hover:bg-gray-750 transition-colors">
                <div className="flex items-start justify-between mb-4">
                  <span className="px-3 py-1 bg-blue-600 rounded-full text-sm">
                    {event.status}
                  </span>
                  <Trophy size={20} className="text-yellow-500" />
                </div>

                <h3 className="text-xl font-bold mb-3">{event.title}</h3>

                <div className="space-y-2 text-sm text-gray-400">
                  <div className="flex items-start gap-2">
                    <Calendar size={16} className="mt-0.5 flex-shrink-0" />
                    <span>{event.date}</span>
                  </div>
                  <div className="flex items-start gap-2">
                    <MapPin size={16} className="mt-0.5 flex-shrink-0" />
                    <span>{event.location}</span>
                  </div>
                  <div className="flex items-start gap-2">
                    <Users size={16} className="mt-0.5 flex-shrink-0" />
                    <span>{event.category}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* News Section */}
        <section>
          <h2 className="text-3xl font-bold mb-8">Últimas Notícias</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {news.map((article) => (
              <div key={article.id} className="bg-gray-800 rounded-xl overflow-hidden hover:bg-gray-750 transition-colors">
                <div className={`h-48 ${article.image} flex items-center justify-center`}>
                  <div className="text-6xl font-bold text-white/10">NEWS</div>
                </div>
                <div className="p-6">
                  <div className="text-sm text-gray-400 mb-2">{article.date}</div>
                  <h3 className="text-xl font-bold mb-3">{article.title}</h3>
                  <p className="text-gray-400">{article.excerpt}</p>
                </div>
              </div>
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}