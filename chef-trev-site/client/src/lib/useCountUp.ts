import { useEffect, useRef, useState } from "react";

export function useCountUp(target: number, durationMs = 1600) {
  // Starts on the real number so the page's HTML says "60", not "0". The effect below rewinds it before it scrolls into view.
  const [value, setValue] = useState(target);
  const ref = useRef<HTMLSpanElement | null>(null);
  const started = useRef(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { setValue(target); return; }
    if (!started.current) setValue(0);
    const io = new IntersectionObserver((entries) => {
      if (entries[0].isIntersecting && !started.current) {
        started.current = true;
        const start = performance.now();
        const tick = (now: number) => {
          // A frame can be stamped slightly before start, which would show a negative count.
          const p = Math.min(Math.max((now - start) / durationMs, 0), 1);
          const eased = 1 - Math.pow(1 - p, 3);
          setValue(Math.round(target * eased));
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      }
    }, { threshold: 0.4 });
    io.observe(el);
    return () => io.disconnect();
  }, [target, durationMs]);
  return { value, ref };
}
