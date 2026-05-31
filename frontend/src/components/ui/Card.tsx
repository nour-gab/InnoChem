import clsx from 'clsx';
export function Card({ children, className, as: Tag = "div" }: any) {
  return (
    <Tag className={clsx("bg-canvas border border-border rounded-lg p-5", className)}>
      {children}
    </Tag>
  );
}
