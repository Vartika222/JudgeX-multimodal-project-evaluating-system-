import { Link } from 'react-router-dom';
import { Terminal } from 'lucide-react';
import { Button } from './ui/button';

export const Header = () => {
  return (
    <header className="fixed top-0 left-0 right-0 z-50 border-b border-primary/20 bg-background/80 backdrop-blur-lg">
      <div className="container mx-auto px-4 h-16 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-2 group">
          <Terminal className="w-6 h-6 text-primary group-hover:text-primary-glow transition-colors" />
          <span className="text-xl font-bold text-glow">&gt;_ JudgeX</span>
        </Link>
        
        <nav className="hidden md:flex items-center gap-4">
          <Link to="/how-it-works">
            <Button variant="ghost" className="text-foreground hover:text-primary hover:bg-primary/10">
              How It Works
            </Button>
          </Link>
          <Link to="/leaderboard">
            <Button variant="ghost" className="text-foreground hover:text-primary hover:bg-primary/10">
              View Leaderboard
            </Button>
          </Link>
          <Link to="/evaluate">
            <Button 
              className="bg-primary hover:bg-primary-glow text-primary-foreground font-semibold shadow-[0_0_8px_rgba(106,247,231,0.2)] hover:shadow-[0_0_12px_rgba(106,247,231,0.3)] transition-all"
            >
              Register Hackathon
            </Button>
          </Link>
        </nav>
      </div>
    </header>
  );
};
