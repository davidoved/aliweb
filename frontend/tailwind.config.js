/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        amazon: {
          dark: '#131921',
          light: '#232f3e',
          orange: '#febd69',
          blue: '#007185',
          yellow: '#ffd814',
          green: '#007600',
        },
        kosher: {
          blue: '#1e3a5f',
          gold: '#c9a227',
        }
      },
      boxShadow: {
        'card': '0 2px 8px rgba(0,0,0,0.1)',
        'card-hover': '0 4px 16px rgba(0,0,0,0.15)',
      }
    },
  },
  plugins: [],
}
