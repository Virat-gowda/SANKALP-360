import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      fontFamily: {
        sans: ["var(--font-active-sans)", "var(--font-inter)", "system-ui", "sans-serif"],
        display: [
          "var(--font-active-display)",
          "var(--font-jakarta)",
          "var(--font-inter)",
          "system-ui",
          "sans-serif",
        ],
        dyslexic: ["var(--font-lexend)", "var(--font-inter)", "system-ui", "sans-serif"],
      },
      colors: {
        canvas: "var(--bg-canvas)",
        surface: "var(--bg-surface)",
        elevated: "var(--bg-elevated)",
        background: "var(--background)",
        foreground: "var(--foreground)",
        card: {
          DEFAULT: "var(--card)",
          foreground: "var(--card-foreground)",
        },
        muted: {
          DEFAULT: "var(--muted)",
          foreground: "var(--muted-foreground)",
        },
        border: "var(--border)",
        primary: {
          DEFAULT: "var(--primary)",
          foreground: "var(--primary-foreground)",
        },
        ink: {
          DEFAULT: "var(--text-primary)",
          muted: "var(--text-secondary)",
          950: "#17153B",
          900: "#1E1B4B",
        },
        calm: {
          50: "#EEF2FF",
          100: "#E0E7FF",
          200: "#BAC8FF",
          300: "#91A7FF",
          400: "#748FFC",
          500: "#4C6EF5",
          600: "#364FC7",
          700: "#2B3F9E",
          800: "#22317C",
          900: "#1B2559",
          teal50: "#E6FCF5",
          teal600: "#0D9488",
          teal700: "#0F766E",
        },
        emergency: {
          DEFAULT: "var(--emergency-red)",
          soft: "var(--emergency-soft)",
          border: "var(--emergency-border)",
          text: "var(--emergency-text)",
        },
        saffron: {
          50: "#FFF4ED",
          100: "#FFE6D5",
          200: "#FFC9A9",
          300: "#FFA372",
          400: "#FF7D3B",
          500: "#FF6B1A",
          600: "#D9480F",
          700: "#B83B0B",
          800: "#942E0D",
          900: "#78280E",
        },
        magenta: {
          50: "#FDF2F8",
          100: "#FCE7F3",
          500: "#EC4899",
          600: "#DB2777",
          700: "#BE185D",
        },
        brand: {
          50: "#EEF2FF",
          100: "#E0E7FF",
          200: "#C7D2FE",
          300: "#A5B4FC",
          400: "#748FFC",
          500: "#4C6EF5",
          600: "#364FC7",
          700: "#2B3F9E",
          800: "#22317C",
          900: "#1E1B4B",
          950: "#12151C",
        },
        borderc: "var(--border-subtle)",
      },
      boxShadow: {
        soft: "0 4px 20px -2px rgba(23, 21, 59, 0.05), 0 2px 8px -2px rgba(23, 21, 59, 0.03)",
        layered: "0 12px 32px -6px rgba(23, 21, 59, 0.08), 0 4px 12px -2px rgba(54, 79, 199, 0.08)",
        glow: "0 8px 24px -4px rgba(217, 72, 15, 0.28)",
      },
      borderRadius: {
        "2xl": "1rem",
        "3xl": "1.5rem",
      },
    },
  },
  plugins: [],
};

export default config;
