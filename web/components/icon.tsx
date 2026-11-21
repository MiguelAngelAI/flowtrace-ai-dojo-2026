import type { CSSProperties } from "react";

const paths = {
  flow: "M4 4h6v6H4zM14 14h6v6h-6zM7 10v7h7M10 7h7v7",
  folder: "M3 7V5h7l2 2h9v12H3z",
  upload: "M12 16V3m-5 5 5-5 5 5M4 15v6h16v-6",
  refresh: "M20 7v5h-5M4 17v-5h5M5.1 8a7.5 7.5 0 0 1 12.4-3L20 8M4 16l2.5 3A7.5 7.5 0 0 0 19 16",
  copy: "M9 9h11v11H9zM15 9V4H4v11h5",
  file: "M14 3H5v18h14V8zM14 3v5h5M8 12h8M8 16h5",
  inspect: "M15.5 15.5 21 21M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0M7 10h6M10 7v6",
  alert: "M12 3 2 21h20zM12 9v5m0 3v1",
  understand: "M4 4h6a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H4zM13 7a3 3 0 0 1 3-3h5v15h-4a4 4 0 0 0-4 2",
  shield: "m12 2 9 4v6c0 5-9 10-9 10S3 17 3 12V6zM8 12l3 3 5-6",
  close: "m6 6 12 12M6 18 18 6",
  arrow: "M4 12h16m-6-6 6 6-6 6",
} as const;

export function Icon({ name, style }: { name: keyof typeof paths; style?: CSSProperties }) {
  return <svg className="icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" style={style}><path d={paths[name]} /></svg>;
}
