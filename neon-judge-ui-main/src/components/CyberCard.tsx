import { ReactNode, CSSProperties } from 'react';
import { cn } from '@/lib/utils';

interface CyberCardProps {
  children: ReactNode;
  className?: string;
  glow?: boolean;
  hover?: boolean;
  style?: CSSProperties;
}

export const CyberCard = ({ children, className, glow = true, hover = true, style }: CyberCardProps) => {
  return (
    <div
      style={style}
      className={cn(
        "relative bg-card border border-primary/30 rounded-sm p-6",
        "transition-all duration-300",
        glow && "shadow-[0_0_8px_rgba(106,247,231,0.15)]",
        hover && "hover:border-primary hover:shadow-[0_0_12px_rgba(106,247,231,0.25)] hover:scale-[1.01]",
        "cyber-corners",
        className
      )}
    >
      {children}
    </div>
  );
};
