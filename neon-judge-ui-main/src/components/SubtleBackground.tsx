export const SubtleBackground = () => {
  return (
    <div className="fixed inset-0 pointer-events-none z-0">
      {/* Static grid pattern */}
      <div 
        className="absolute inset-0 opacity-30"
        style={{
          backgroundImage: `
            linear-gradient(rgba(106, 247, 231, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(106, 247, 231, 0.03) 1px, transparent 1px)
          `,
          backgroundSize: '80px 80px',
        }}
      />
      
      {/* Subtle radial gradient overlay */}
      <div 
        className="absolute inset-0"
        style={{
          background: 'radial-gradient(circle at 50% 50%, rgba(106, 247, 231, 0.02) 0%, transparent 50%)',
        }}
      />
      
      {/* Corner accents */}
      <div className="absolute top-0 left-0 w-96 h-96 bg-primary/5 rounded-full blur-3xl" />
      <div className="absolute bottom-0 right-0 w-96 h-96 bg-primary/5 rounded-full blur-3xl" />
    </div>
  );
};
