import clsx from 'clsx';
import { useState } from 'react';
import { Button } from '@/components/ui/Button';

export function HITLGate({ gateId, blocked, label, description, onProceed }: any) {
  const [checked, setChecked] = useState(false);
  return (
    <div className={clsx("mt-8 border rounded-lg p-5", blocked ? "border-border bg-surface" : "border-accent-border bg-accent-bg")}>
      <div className="flex items-start gap-3">
        <div className={clsx("w-6 h-6 rounded border-2 flex items-center justify-center flex-shrink-0 mt-0.5 cursor-pointer transition-colors", checked ? "bg-accent border-accent" : "border-border-hover bg-canvas")} onClick={() => !blocked && setChecked(c => !c)}>
          {checked && <span className="text-canvas text-xs">✓</span>}
        </div>
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-0.5">
            <span className="text-xs font-medium text-text-faint uppercase tracking-wide">Gate {gateId}</span>
          </div>
          <p className="text-sm font-medium text-text">{label}</p>
          <p className="text-xs text-text-muted mt-0.5">{description}</p>
        </div>
        <Button variant="primary" size="sm" disabled={blocked || !checked} onClick={onProceed}>Proceed</Button>
      </div>
    </div>
  );
}
