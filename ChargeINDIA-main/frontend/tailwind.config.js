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
        background: '#F7F9FC',
        card: '#FFFFFF',
        surface: '#F1F5F9',
        border: 'rgba(15, 23, 42, 0.08)',
        electric: {
          green: '#059669',
          cyan: '#0284C7',
          blue: '#1D4ED8',
          amber: '#D97706',
          red: '#E11D48'
        }
      },
      fontFamily: {
        sans: ['"Times New Roman"', 'Times', 'serif'],
        display: ['"Times New Roman"', 'Times', 'serif'],
        mono: ['"Times New Roman"', 'Times', 'serif'],
        serif: ['"Times New Roman"', 'Times', 'serif']
      },
      boxShadow: {
        'glow-green': '0 10px 28px -8px rgba(5, 150, 105, 0.25)',
        'glow-cyan': '0 10px 28px -8px rgba(2, 132, 199, 0.25)',
        'glow-amber': '0 10px 28px -8px rgba(217, 119, 6, 0.22)',
        'glass': '0 12px 36px -12px rgba(15, 23, 42, 0.10)'
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'flow': 'flow 2s linear infinite',
        'ripple': 'ripple 1.8s cubic-bezier(0, 0.2, 0.8, 1) infinite',
      },
      keyframes: {
        flow: {
          '0%': { strokeDashoffset: '100' },
          '100%': { strokeDashoffset: '0' },
        },
        ripple: {
          '0%': { transform: 'scale(0.8)', opacity: '1' },
          '100%': { transform: 'scale(2.4)', opacity: '0' }
        }
      }
    },
  },
  plugins: [],
}
