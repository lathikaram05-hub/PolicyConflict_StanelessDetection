/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#2563EB",
        success: "#10B981",
        warning: "#F59E0B",
        critical: "#EF4444",
        surface: "#FAFAFA",
        border: "#F4F4F5",
        background: "#FFFFFF",
        foreground: "#09090B",
        muted: "#F1F5F9",
        "muted-foreground": "#64748B"
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      }
    },
  },
  plugins: [],
}
