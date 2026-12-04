import React from 'react';

interface KeepTripLogoProps {
  className?: string;
  size?: 'sm' | 'md' | 'lg';
  showWordmark?: boolean;
  inverted?: boolean;
}

// Keep Family CI — the exact Keep121 arch with a location pin.
export const KeepTripLogo: React.FC<KeepTripLogoProps> = ({
  className = '',
  size = 'md',
  showWordmark = true,
  inverted = false
}) => {
  const iconSize = { sm: 24, md: 28, lg: 36 }[size];
  const wordHeight = iconSize * 0.9;
  const color = inverted ? '#ffffff' : '#23306B';
  return (
    <div className={`inline-flex items-center gap-1.5 ${className}`} role="img" aria-label="KeepTrip" style={{ color }}>
      <svg viewBox="0 0 48 48" width={iconSize} height={iconSize} aria-hidden="true" focusable="false" className="shrink-0">
        <path d="M12 40V22a12 12 0 0 1 24 0v18" fill="none" stroke="currentColor" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round" />
        <path d="M24 21a7 7 0 0 1 7 7c0 4-7 10-7 10s-7-6-7-10a7 7 0 0 1 7-7z" fill="#F2A541" />
        <circle cx="24" cy="28" r="2.4" fill="#23306B" />
      </svg>
      {showWordmark && (
        <svg viewBox="-3 3 206 54" width={wordHeight * 206 / 54} height={wordHeight} aria-hidden="true" focusable="false" className="shrink-0">
          <g fill="none" stroke="currentColor" strokeWidth="4.6" strokeLinecap="round" strokeLinejoin="round">
            <path d="M0 8V40M19 8L3 25M8 20L20 40 M28 29H50A11 11 0 1 0 48 35.3 M56 29H78A11 11 0 1 0 76 35.3 M86 18V52" /><circle cx="97" cy="29" r="11" />
            <path d="M116 8h24M128 8v32 M147 18v22m0-12q2-11 13-10 M168 18v22M168 10v.2 M178 18v34m0-23a11 11 0 1 1 22 0 11 11 0 1 1-22 0" />
          </g>
        </svg>
      )}
    </div>
  );
};
