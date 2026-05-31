import type { Config } from "tailwindcss";
export default {
  content: ["./src/**/*.{ts,tsx}", "./index.html"],
  theme: {
    extend: {
      colors: {
        canvas:      "#FAF9F6",
        surface:     "#FFFFFF",
        border:      "#E4E1DA",
        "border-hover": "#D0C9C0",
        text:        "#4A4441",
        "text-muted": "#8A817C",
        "text-faint": "#B5ACA5",
        
        sage:        "#9AA58F",
        "sage-light": "#E9ECE5",
        "sage-dark":  "#6F7C65",
        
        violet:      "#93889B",
        "violet-light": "#ECEAF0",
        "violet-dark":  "#685C71",
        
        brown:       "#A89689",
        "brown-light": "#F2EFEB",
        "brown-dark":  "#756255",
        
        risk_low:    "#9AA58F",
        risk_med:    "#93889B",
        risk_high:   "#A89689",
        shap_pos:    "#9AA58F",
        shap_neg:    "#A89689",
      },
      fontFamily: {
        sans: ["Inter", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"],
      },
      boxShadow: {
        'sleek': '0 4px 30px -4px rgba(74, 68, 65, 0.06), 0 0 4px rgba(74, 68, 65, 0.03)',
      }
    },
  },
} satisfies Config;
