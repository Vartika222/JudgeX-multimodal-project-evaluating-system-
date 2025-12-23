import { useState } from 'react';
import { Header } from '@/components/Header';
import { SubtleBackground } from '@/components/SubtleBackground';
import { CyberCard } from '@/components/CyberCard';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Github, Upload, Sparkles, Code, Palette, Lightbulb, Scale, Wrench } from 'lucide-react';
import { useToast } from '@/hooks/use-toast';
import { EvaluationForm } from '@/components/EvaluationForm';

const Evaluate = () => {
  const [githubUrl, setGithubUrl] = useState('');
  const [selectedPersona, setSelectedPersona] = useState('');
  const [showEvaluationForm, setShowEvaluationForm] = useState(false);
  const { toast } = useToast();

  const personas = [
    { id: 'innovation', name: 'Innovation Judge', icon: Lightbulb, color: 'text-yellow-400', desc: 'Evaluates creativity and novel solutions' },
    { id: 'ui', name: 'UI/UX Judge', icon: Palette, color: 'text-pink-400', desc: 'Focuses on design and user experience' },
    { id: 'code', name: 'Code Quality Judge', icon: Code, color: 'text-blue-400', desc: 'Analyzes code structure and best practices' },
    { id: 'balanced', name: 'Balanced Judge', icon: Scale, color: 'text-primary', desc: 'Comprehensive evaluation across all areas' },
    { id: 'custom', name: 'Custom Judge', icon: Wrench, color: 'text-purple-400', desc: 'Define your own evaluation criteria' },
  ];

  const handleFetch = () => {
    if (!githubUrl) {
      toast({
        title: 'Error',
        description: 'Please enter a GitHub URL',
        variant: 'destructive',
      });
      return;
    }
    toast({
      title: 'Fetching repository...',
      description: 'Analyzing project structure',
    });
  };

  const handleEvaluate = () => {
    if (!selectedPersona) {
      toast({
        title: 'Select a Judge',
        description: 'Please choose a judge persona',
        variant: 'destructive',
      });
      return;
    }
    setShowEvaluationForm(true);
    toast({
      title: 'Evaluation Started',
      description: 'AI is analyzing your project...',
    });
  };

  return (
    <div className="min-h-screen relative overflow-hidden">
      <SubtleBackground />
      <Header />
      
      <main className="relative z-10 pt-24 pb-20">
        <div className="container mx-auto px-4">
          <div className="text-center mb-12 animate-slide-up">
            <h1 className="text-5xl font-bold mb-4 text-glow">
              <span className="text-primary font-mono">&gt;</span> Evaluate Project
            </h1>
            <p className="text-xl text-muted-foreground font-mono">
              Submit your project for AI-powered evaluation
            </p>
          </div>

          <div className="max-w-5xl mx-auto space-y-8">
            {/* GitHub Input */}
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.1s', animationFillMode: 'backwards' }}>
              <div className="flex items-center gap-3 mb-4">
                <Github className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-bold">GitHub Repository</h2>
              </div>
              <div className="space-y-4">
                <div>
                  <Label htmlFor="github" className="text-foreground/90 font-mono">Repository URL</Label>
                  <div className="flex gap-3 mt-2">
                    <Input 
                      id="github"
                      placeholder="https://github.com/username/project"
                      value={githubUrl}
                      onChange={(e) => setGithubUrl(e.target.value)}
                      className="flex-1 bg-background/50 border-primary/30 focus:border-primary font-mono"
                    />
                    <Button 
                      onClick={handleFetch}
                      className="bg-primary hover:bg-primary-glow text-primary-foreground shadow-[0_0_8px_rgba(106,247,231,0.2)]"
                    >
                      Fetch Repo
                    </Button>
                  </div>
                </div>
              </div>
            </CyberCard>

            {/* Alternative Upload */}
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.2s', animationFillMode: 'backwards' }}>
              <div className="flex items-center gap-3 mb-4">
                <Upload className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-bold">Alternative Submission</h2>
              </div>
              <div className="space-y-4">
                <div>
                  <Label className="text-foreground/90 font-mono">Google Sheets / Presentation URL</Label>
                  <Input 
                    placeholder="https://docs.google.com/..."
                    className="mt-2 bg-background/50 border-primary/30 focus:border-primary font-mono"
                  />
                </div>
                <div className="text-center py-8 border-2 border-dashed border-primary/30 rounded-sm hover:border-primary/50 transition-colors cursor-pointer">
                  <Upload className="w-12 h-12 text-primary/50 mx-auto mb-3" />
                  <p className="text-sm text-muted-foreground">Drop files here or click to upload</p>
                  <p className="text-xs text-muted-foreground mt-1 font-mono">PPT, PDF, Images accepted</p>
                </div>
              </div>
            </CyberCard>

            {/* Judge Personas */}
            <CyberCard className="animate-slide-up" style={{ animationDelay: '0.3s', animationFillMode: 'backwards' }}>
              <div className="flex items-center gap-3 mb-6">
                <Sparkles className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-bold">Select Judge Persona</h2>
              </div>
              <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
                {personas.map((persona) => (
                  <div
                    key={persona.id}
                    onClick={() => setSelectedPersona(persona.id)}
                    className={`
                      p-4 border rounded-sm cursor-pointer transition-all duration-300
                      ${selectedPersona === persona.id 
                        ? 'border-primary bg-primary/10 shadow-[0_0_8px_rgba(106,247,231,0.2)]' 
                        : 'border-primary/30 hover:border-primary/50 bg-card/50'
                      }
                    `}
                  >
                    <persona.icon className={`w-8 h-8 mb-3 ${persona.color}`} />
                    <h3 className="font-bold mb-1">{persona.name}</h3>
                    <p className="text-xs text-muted-foreground">{persona.desc}</p>
                  </div>
                ))}
              </div>
            </CyberCard>

            {/* Run Evaluation */}
            <div className="text-center animate-slide-up" style={{ animationDelay: '0.4s', animationFillMode: 'backwards' }}>
              <Button 
                size="lg"
                onClick={handleEvaluate}
                className="bg-primary hover:bg-primary-glow text-primary-foreground font-bold text-lg px-16 py-6 shadow-[0_0_12px_rgba(106,247,231,0.3)] hover:shadow-[0_0_18px_rgba(106,247,231,0.5)] transition-all"
              >
                <Sparkles className="w-5 h-5 mr-2" />
                Run Evaluation
              </Button>
            </div>
          </div>
        </div>
      </main>

      <div className="scan-lines" />
    </div>
  );
};

export default Evaluate;
