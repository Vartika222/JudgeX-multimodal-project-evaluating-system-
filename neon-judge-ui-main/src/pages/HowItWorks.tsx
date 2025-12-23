import { Header } from '@/components/Header';
import { SubtleBackground } from '@/components/SubtleBackground';
import { CyberCard } from '@/components/CyberCard';
import { Upload, Brain, BarChart3, FileText, CheckCircle } from 'lucide-react';

const HowItWorks = () => {
  const steps = [
    {
      icon: Upload,
      title: '1. Submit Project',
      desc: 'Upload your GitHub repository or presentation materials',
    },
    {
      icon: Brain,
      title: '2. Select Judge Persona',
      desc: 'Choose from specialized AI judges or create custom criteria',
    },
    {
      icon: BarChart3,
      title: '3. AI Analysis',
      desc: 'Advanced algorithms evaluate code, UI, innovation, and documentation',
    },
    {
      icon: FileText,
      title: '4. Receive Report',
      desc: 'Get comprehensive feedback with scores and suggestions',
    },
    {
      icon: CheckCircle,
      title: '5. View Rankings',
      desc: 'Check the leaderboard and compare with other projects',
    },
  ];

  return (
    <div className="min-h-screen relative overflow-hidden">
      <SubtleBackground />
      <Header />
      
      <main className="relative z-10 pt-24 pb-20">
        <div className="container mx-auto px-4">
          <div className="text-center mb-16 animate-slide-up">
            <h1 className="text-5xl font-bold mb-4 text-glow">
              <span className="text-primary font-mono">&gt;</span> How JudgeX Works
            </h1>
            <p className="text-xl text-muted-foreground font-mono">
              Five simple steps to comprehensive project evaluation
            </p>
          </div>

          <div className="max-w-6xl mx-auto space-y-8">
            {steps.map((step, index) => (
              <div 
                key={index}
                className="animate-slide-in"
                style={{ animationDelay: `${index * 0.1}s`, animationFillMode: 'backwards' }}
              >
                <CyberCard className="flex items-start gap-6 group">
                  <div className="flex-shrink-0 w-16 h-16 rounded-sm bg-primary/10 border border-primary flex items-center justify-center group-hover:bg-primary/20 transition-colors">
                    <step.icon className="w-8 h-8 text-primary" />
                  </div>
                  
                  <div className="flex-1">
                    <h3 className="text-2xl font-bold mb-2 text-primary">{step.title}</h3>
                    <p className="text-lg text-foreground/90">{step.desc}</p>
                  </div>

                  <div className="hidden lg:block w-24 h-24 border border-primary/30 rounded-sm relative">
                    <div className="absolute inset-2 border border-primary/50 rounded-sm" />
                    <div className="absolute inset-4 bg-primary/10" />
                  </div>
                </CyberCard>
              </div>
            ))}
          </div>

          <div className="mt-16 p-8 bg-card/50 border border-primary/30 rounded-sm backdrop-blur-sm max-w-4xl mx-auto">
            <h2 className="text-2xl font-bold text-center mb-6 text-primary font-mono">
              &gt; Why Choose JudgeX?
            </h2>
            <div className="grid md:grid-cols-3 gap-6 text-center">
              <div>
                <div className="text-4xl font-bold text-primary mb-2">99%</div>
                <div className="text-sm text-muted-foreground">Accuracy Rate</div>
              </div>
              <div>
                <div className="text-4xl font-bold text-primary mb-2">&lt;2min</div>
                <div className="text-sm text-muted-foreground">Evaluation Time</div>
              </div>
              <div>
                <div className="text-4xl font-bold text-primary mb-2">5+</div>
                <div className="text-sm text-muted-foreground">Judge Personas</div>
              </div>
            </div>
          </div>
        </div>
      </main>

      <div className="scan-lines" />
    </div>
  );
};

export default HowItWorks;
