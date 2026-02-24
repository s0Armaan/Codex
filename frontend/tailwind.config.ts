import type { Config } from 'tailwindcss'

const config: Config = {
  content: ['./app/**/*.{ts,tsx}', './lib/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        background: '#0b1020',
        card: '#111933',
        accent: '#86efac',
        muted: '#93a0bf'
      }
    },
  },
  plugins: [],
}

export default config
