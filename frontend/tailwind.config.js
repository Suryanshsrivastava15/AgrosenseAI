/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        slate: {
          850: '#151e2e',
          925: '#0b1120',
          950: '#020617',
        },
        emerald: {
          450: '#10b981',
          glow: '#34d399',
        }
      },
      boxShadow: {
        'neon': '0 0 25px -4px rgba(16, 185, 129, 0.45)',
        'neon-strong': '0 0 35px -2px rgba(16, 185, 129, 0.65)',
        'glass': '0 8px 32px 0 rgba(0, 0, 0, 0.37)',
      },
      animation: {
        'scan-line': 'scan 2.4s ease-in-out infinite alternate',
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'radar': 'radarSweep 4s linear infinite',
      },
      keyframes: {
        scan: {
          '0%': { top: '0%', opacity: '0.8' },
          '50%': { opacity: '1' },
          '100%': { top: '96%', opacity: '0.8' },
        },
        radarSweep: {
          '0%': { transform: 'rotate(0deg)' },
          '100%': { transform: 'rotate(360deg)' },
        }
      },
      backdropBlur: {
        xs: '2px',
      }
    },
  },
  plugins: [],
}
