import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Header } from '@/components/Header';
import { SubtleBackground } from '@/components/SubtleBackground';
import { CyberCard } from '@/components/CyberCard';
import { Button } from '@/components/ui/button';
import { Trophy, Medal, Award, TrendingUp } from 'lucide-react';

const Leaderboard = () => {
  const [filter, setFilter] = useState('all');
  const navigate = useNavigate();

  const projects = [
    { rank: 1, name: 'AI Chat Platform', score: 95, team: 'Team Alpha', persona: 'Balanced', date: '2025-11-15' },
    { rank: 2, name: 'Smart Healthcare App', score: 92, team: 'MediTech', persona: 'Innovation', date: '2025-11-14' },
    { rank: 3, name: 'EcoTracker', score: 90, team: 'GreenCode', persona: 'UI Judge', date: '2025-11-14' },
    { rank: 4, name: 'FinanceAI', score: 88, team: 'MoneyMinds', persona: 'Code Quality', date: '2025-11-13' },
    { rank: 5, name: 'EduLearn Pro', score: 86, team: 'LearnLab', persona: 'Balanced', date: '2025-11-13' },
    { rank: 6, name: 'TaskMaster 2.0', score: 85, team: 'Productivity Inc', persona: 'UI Judge', date: '2025-11-12' },
    { rank: 7, name: 'Social Connect', score: 83, team: 'NetWorkers', persona: 'Innovation', date: '2025-11-12' },
    { rank: 8, name: 'Data Viz Studio', score: 82, team: 'ChartMakers', persona: 'Code Quality', date: '2025-11-11' },
  ];

  const getRankIcon = (rank: number) => {
    switch (rank) {
      case 1:
        return <Trophy className="w-6 h-6 text-yellow-400" />;
      case 2:
        return <Medal className="w-6 h-6 text-gray-400" />;
      case 3:
        return <Award className="w-6 h-6 text-orange-400" />;
      default:
        return <span className="text-lg font-bold text-muted-foreground">#{rank}</span>;
    }
  };

  return (
    <div className="min-h-screen relative overflow-hidden">
      <SubtleBackground />
      <Header />
      
      <main className="relative z-10 pt-24 pb-20">
        <div className="container mx-auto px-4">
          <div className="text-center mb-12 animate-slide-up">
            <h1 className="text-5xl font-bold mb-4 text-glow">
              <span className="text-primary font-mono">&gt;</span> Leaderboard
            </h1>
            <p className="text-xl text-muted-foreground font-mono">
              Top evaluated projects ranked by score
            </p>
          </div>

          {/* Filters */}
          <div className="flex flex-wrap justify-center gap-3 mb-8 animate-slide-up" style={{ animationDelay: '0.1s', animationFillMode: 'backwards' }}>
            {['all', 'Balanced', 'Innovation', 'UI Judge', 'Code Quality'].map((f) => (
              <Button
                key={f}
                variant={filter === f ? 'default' : 'outline'}
                onClick={() => setFilter(f)}
                className={
                  filter === f
                    ? 'bg-primary text-primary-foreground shadow-[0_0_15px_rgba(106,247,231,0.4)]'
                    : 'border-primary/30 hover:border-primary hover:bg-primary/10'
                }
              >
                {f === 'all' ? 'All Projects' : f}
              </Button>
            ))}
          </div>

          {/* Leaderboard Table */}
          <CyberCard className="animate-slide-up overflow-hidden" style={{ animationDelay: '0.2s', animationFillMode: 'backwards' }}>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-primary/30">
                    <th className="text-left p-4 font-mono text-primary">Rank</th>
                    <th className="text-left p-4 font-mono text-primary">Project</th>
                    <th className="text-left p-4 font-mono text-primary">Team</th>
                    <th className="text-left p-4 font-mono text-primary">Judge</th>
                    <th className="text-left p-4 font-mono text-primary">Score</th>
                    <th className="text-left p-4 font-mono text-primary">Date</th>
                    <th className="text-left p-4 font-mono text-primary">Action</th>
                  </tr>
                </thead>
                <tbody>
                  {projects.map((project, index) => (
                    <tr
                      key={project.rank}
                      className="border-b border-primary/10 hover:bg-primary/5 transition-colors group"
                      style={{
                        animation: 'slide-in 0.5s ease-out',
                        animationDelay: `${0.3 + index * 0.05}s`,
                        animationFillMode: 'backwards',
                      }}
                    >
                      <td className="p-4">
                        <div className="flex items-center gap-2">
                          {getRankIcon(project.rank)}
                        </div>
                      </td>
                      <td className="p-4 font-semibold">{project.name}</td>
                      <td className="p-4 text-muted-foreground">{project.team}</td>
                      <td className="p-4">
                        <span className="px-2 py-1 bg-primary/10 border border-primary/30 rounded text-xs font-mono">
                          {project.persona}
                        </span>
                      </td>
                      <td className="p-4">
                        <div className="flex items-center gap-2">
                          <span className="text-2xl font-bold text-primary">{project.score}</span>
                          <TrendingUp className="w-4 h-4 text-green-400 opacity-0 group-hover:opacity-100 transition-opacity" />
                        </div>
                      </td>
                      <td className="p-4 text-muted-foreground font-mono text-sm">{project.date}</td>
                      <td className="p-4">
                        <Button
                          size="sm"
                          variant="outline"
                          onClick={() => navigate('/report', { state: { project } })}
                          className="border-primary/30 hover:border-primary hover:bg-primary/10 text-xs"
                        >
                          View Report
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CyberCard>

          {/* Stats */}
          <div className="grid md:grid-cols-4 gap-4 mt-8">
            {[
              { label: 'Total Projects', value: projects.length },
              { label: 'Average Score', value: '87.6' },
              { label: 'Highest Score', value: '95' },
              { label: 'Active Judges', value: '5' },
            ].map((stat, index) => (
              <div
                key={stat.label}
                className="p-6 bg-card/50 border border-primary/20 rounded-sm backdrop-blur-sm text-center hover:border-primary/40 transition-colors animate-slide-up"
                style={{ animationDelay: `${0.5 + index * 0.1}s`, animationFillMode: 'backwards' }}
              >
                <div className="text-3xl font-bold text-primary mb-2">{stat.value}</div>
                <div className="text-sm text-muted-foreground font-mono">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </main>

      <div className="scan-lines" />
    </div>
  );
};

export default Leaderboard;
