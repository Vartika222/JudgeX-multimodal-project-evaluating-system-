import { useLocation } from 'react-router-dom';
import { Header } from '@/components/Header';
import { SubtleBackground } from '@/components/SubtleBackground';
import { CyberCard } from '@/components/CyberCard';
import { Button } from '@/components/ui/button';
import { Download, Github, Calendar, User } from 'lucide-react';

const Report = () => {
  const location = useLocation();
  const project = location.state?.project || {
    name: 'Sample Project',
    team: 'Demo Team',
    persona: 'Balanced Judge',
    date: new Date().toLocaleDateString(),
    score: 90,
  };
  const scores = [
    { name: 'Code Quality', score: 92, color: 'text-blue-400' },
    { name: 'UI/UX Design', score: 88, color: 'text-pink-400' },
    { name: 'Innovation', score: 95, color: 'text-yellow-400' },
    { name: 'Documentation', score: 85, color: 'text-green-400' },
    { name: 'Complexity', score: 90, color: 'text-purple-400' },
  ];

  const overallScore = project.score;

  return (
    <div className="min-h-screen relative overflow-hidden">
      <SubtleBackground />
      <Header />
      
      <main className="relative z-10 pt-24 pb-20">
        <div className="container mx-auto px-4 max-w-7xl">
          {/* Header Info */}
          <div className="mb-8 animate-slide-up">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
              <div>
                <h1 className="text-4xl font-bold mb-2">{project.name}</h1>
                <div className="flex flex-wrap items-center gap-4 text-sm text-muted-foreground font-mono">
                  <div className="flex items-center gap-2">
                    <Github className="w-4 h-4 text-primary" />
                    <span>github.com/{project.team.toLowerCase().replace(/\s+/g, '-')}/{project.name.toLowerCase().replace(/\s+/g, '-')}</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <User className="w-4 h-4 text-primary" />
                    <span>{project.persona}</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <Calendar className="w-4 h-4 text-primary" />
                    <span>{project.date}</span>
                  </div>
                </div>
              </div>
              <Button className="bg-primary hover:bg-primary-glow text-primary-foreground shadow-[0_0_8px_rgba(106,247,231,0.2)]">
                <Download className="w-4 h-4 mr-2" />
                Download Report
              </Button>
            </div>
          </div>

          {/* Score Overview */}
          <div className="grid lg:grid-cols-2 gap-8 mb-8">
            {/* Overall Score */}
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.1s', animationFillMode: 'backwards' }}>
              <h2 className="text-2xl font-bold mb-6 text-primary">Overall Score</h2>
              <div className="flex items-center justify-center">
                <div className="relative w-48 h-48">
                  <svg className="w-full h-full transform -rotate-90">
                    <circle
                      cx="96"
                      cy="96"
                      r="88"
                      stroke="hsl(var(--muted))"
                      strokeWidth="12"
                      fill="none"
                    />
                    <circle
                      cx="96"
                      cy="96"
                      r="88"
                      stroke="hsl(var(--primary))"
                      strokeWidth="12"
                      fill="none"
                      strokeDasharray={`${2 * Math.PI * 88}`}
                      strokeDashoffset={`${2 * Math.PI * 88 * (1 - overallScore / 100)}`}
                      className="transition-all duration-1000"
                      style={{ filter: 'drop-shadow(0 0 10px hsl(var(--primary)))' }}
                    />
                  </svg>
                  <div className="absolute inset-0 flex items-center justify-center">
                    <div className="text-center">
                      <div className="text-5xl font-bold text-primary text-glow">{overallScore}</div>
                      <div className="text-sm text-muted-foreground font-mono">/ 100</div>
                    </div>
                  </div>
                </div>
              </div>
            </CyberCard>

            {/* Radar Chart Placeholder */}
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.2s', animationFillMode: 'backwards' }}>
              <h2 className="text-2xl font-bold mb-6 text-primary">Score Distribution</h2>
              <div className="flex items-center justify-center h-64">
                <div className="text-center text-muted-foreground font-mono">
                  <div className="text-6xl mb-4">📊</div>
                  <p>Radar chart visualization</p>
                </div>
              </div>
            </CyberCard>
          </div>

          {/* Individual Scores */}
          <div className="grid md:grid-cols-2 lg:grid-cols-5 gap-4 mb-8">
            {scores.map((score, index) => (
              <CyberCard 
                key={score.name}
                className="text-center animate-slide-up"
                style={{ animationDelay: `${0.3 + index * 0.1}s`, animationFillMode: 'backwards' }}
              >
                <div className={`text-4xl font-bold mb-2 ${score.color}`}>{score.score}</div>
                <div className="text-sm font-mono">{score.name}</div>
              </CyberCard>
            ))}
          </div>

          {/* Analysis Sections */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.8s', animationFillMode: 'backwards' }}>
              <h3 className="text-xl font-bold text-green-400 mb-4 font-mono">&gt; Strengths</h3>
              <ul className="space-y-2 text-sm font-mono">
                <li className="text-foreground/80">• Clean code architecture</li>
                <li className="text-foreground/80">• Excellent UI design</li>
                <li className="text-foreground/80">• Novel approach to problem</li>
              </ul>
            </CyberCard>

            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.9s', animationFillMode: 'backwards' }}>
              <h3 className="text-xl font-bold text-yellow-400 mb-4 font-mono">&gt; Weaknesses</h3>
              <ul className="space-y-2 text-sm font-mono">
                <li className="text-foreground/80">• Limited error handling</li>
                <li className="text-foreground/80">• Documentation could be improved</li>
                <li className="text-foreground/80">• Test coverage is low</li>
              </ul>
            </CyberCard>

            <CyberCard className="animate-slide-up" style={{ animationDelay: '1s', animationFillMode: 'backwards' }}>
              <h3 className="text-xl font-bold text-primary mb-4 font-mono">&gt; Suggestions</h3>
              <ul className="space-y-2 text-sm font-mono">
                <li className="text-foreground/80">• Add unit tests</li>
                <li className="text-foreground/80">• Improve API documentation</li>
                <li className="text-foreground/80">• Consider edge cases</li>
              </ul>
            </CyberCard>
          </div>

          {/* Detailed Analysis */}
          <div className="space-y-6">
            {['Code Analysis', 'UI/UX Analysis', 'Documentation Review', 'Innovation Assessment', 'Plagiarism Check'].map((section, index) => (
              <CyberCard 
                key={section}
                className="animate-slide-up"
                style={{ animationDelay: `${1.1 + index * 0.1}s`, animationFillMode: 'backwards' }}
              >
                <h3 className="text-xl font-bold text-primary mb-4 font-mono">&gt; {section}</h3>
                <div className="bg-background/50 p-4 rounded border border-primary/20 font-mono text-sm text-foreground/90">
                  <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Detailed AI-generated analysis would appear here with specific insights, code snippets, and recommendations.</p>
                </div>
              </CyberCard>
            ))}
          </div>
        </div>
      </main>

      <div className="scan-lines" />
    </div>
  );
};

export default Report;
