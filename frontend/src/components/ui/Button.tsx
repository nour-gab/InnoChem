import clsx from 'clsx';
export function Button({ children, variant = "primary", size = "md", loading = false, className, ...props }: any) {
  const base = "inline-flex items-center justify-center font-medium rounded transition-colors focus:outline-none focus:ring-2 focus:ring-accent focus:ring-offset-1 disabled:opacity-50 disabled:cursor-not-allowed";
  const variants: any = { primary: "bg-text text-canvas hover:bg-[#333]", secondary: "bg-surface text-text border border-border hover:bg-[#EEEEE9]", ghost: "text-text-muted hover:bg-surface hover:text-text", danger: "bg-[#B91C1C] text-canvas hover:bg-[#991B1B]" };
  const sizes: any = { sm: "px-3 py-1.5 text-xs", md: "px-4 py-2 text-sm", lg: "px-5 py-2.5 text-base" };
  return (
    <button className={clsx(base, variants[variant], sizes[size], className)} {...props}>
      {loading ? <span className="mr-2">...</span> : null}
      {children}
    </button>
  );
}
