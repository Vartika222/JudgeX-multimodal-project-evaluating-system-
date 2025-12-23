import { Link } from 'react-router-dom';
import { SubtleBackground } from '@/components/SubtleBackground';
import { Header } from '@/components/Header';
import { Button } from '@/components/ui/button';
import { Trophy, Code, TrendingUp } from 'lucide-react';

const Landing = () => {
  return (
    <div className="min-h-screen relative overflow-hidden">
      <SubtleBackground />
      <Header />
      
      <main className="relative z-10 pt-24">
        {/* Hero Section */}
        <section className="container mx-auto px-4 py-20 text-center">
          <div className="animate-slide-up">
            <h1 className="text-6xl md:text-8xl font-bold mb-6 text-glow">
              JudgeX
            </h1>
            <p className="text-2xl md:text-3xl text-primary mb-4 font-semibold">
              Making judgement easier.
            </p>
            <p className="text-lg text-muted-foreground font-mono mb-12">
              &gt; AI-driven hackathon evaluation platform
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-6 max-w-4xl mx-auto mt-16">
            <Link to="/evaluate" className="animate-slide-up" style={{ animationDelay: '0.1s', animationFillMode: 'backwards' }}>
              <div className="relative group p-8 bg-card border border-primary/30 rounded-sm hover:border-primary transition-all duration-300 hover:shadow-[0_0_12px_rgba(106,247,231,0.3)] cyber-corners h-full">
                <Code className="w-12 h-12 text-primary mx-auto mb-4 group-hover:scale-110 transition-transform" />
                <h3 className="text-xl font-bold mb-2">Evaluate Project</h3>
                <p className="text-sm text-muted-foreground">Submit and analyze hackathon projects</p>
              </div>
            </Link>

            <Link to="/leaderboard" className="animate-slide-up" style={{ animationDelay: '0.2s', animationFillMode: 'backwards' }}>
              <div className="relative group p-8 bg-card border border-primary/30 rounded-sm hover:border-primary transition-all duration-300 hover:shadow-[0_0_12px_rgba(106,247,231,0.3)] cyber-corners h-full">
                <Trophy className="w-12 h-12 text-primary mx-auto mb-4 group-hover:scale-110 transition-transform" />
                <h3 className="text-xl font-bold mb-2">View Leaderboard</h3>
                <p className="text-sm text-muted-foreground">Check rankings and scores</p>
              </div>
            </Link>

            <Link to="/how-it-works" className="animate-slide-up" style={{ animationDelay: '0.3s', animationFillMode: 'backwards' }}>
              <div className="relative group p-8 bg-card border border-primary/30 rounded-sm hover:border-primary transition-all duration-300 hover:shadow-[0_0_12px_rgba(106,247,231,0.3)] cyber-corners h-full">
                <TrendingUp className="w-12 h-12 text-primary mx-auto mb-4 group-hover:scale-110 transition-transform" />
                <h3 className="text-xl font-bold mb-2">Learn How It Works</h3>
                <p className="text-sm text-muted-foreground">Understand the evaluation process</p>
              </div>
            </Link>
          </div>

          <div className="mt-16 animate-slide-up" style={{ animationDelay: '0.4s', animationFillMode: 'backwards' }}>
            <Link to="/evaluate">
              <Button 
                size="lg"
                className="bg-primary hover:bg-primary-glow text-primary-foreground font-bold text-lg px-12 py-6 shadow-[0_0_12px_rgba(106,247,231,0.3)] hover:shadow-[0_0_18px_rgba(106,247,231,0.5)] transition-all"
              >
                Start Evaluating Now
              </Button>
            </Link>
          </div>
        </section>

        {/* Features Grid */}
        <section className="container mx-auto px-4 py-20">
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              { title: 'AI-Powered Analysis', desc: 'Advanced algorithms for fair evaluation' },
              { title: 'Multiple Personas', desc: 'Evaluate from different judge perspectives' },
              { title: 'Instant Reports', desc: 'Get detailed feedback immediately' },
              { title: 'Fair Scoring', desc: 'Unbiased, consistent judgement' },
            ].map((feature, i) => (
              <div 
                key={i} 
                className="p-6 bg-card/50 border border-primary/20 rounded-sm backdrop-blur-sm hover:border-primary/50 transition-all"
              >
                <h3 className="text-lg font-bold text-primary mb-2 font-mono">&gt; {feature.title}</h3>
                <p className="text-sm text-muted-foreground">{feature.desc}</p>
              </div>
            ))}
          </div>
        </section>
      </main>

      <div className="scan-lines" />
    </div>
  );
};

export default Landing;
