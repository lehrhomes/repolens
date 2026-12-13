import type { SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement> & { size?: number };

function base(size = 16): SVGProps<SVGSVGElement> {
  return {
    width: size,
    height: size,
    viewBox: "0 0 20 20",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: 1.5,
    strokeLinecap: "round",
    strokeLinejoin: "round",
    "aria-hidden": true
  };
}

export function IconLogo({ size = 20, ...props }: IconProps) {
  return (
    <svg width={size} height={size} viewBox="0 0 64 64" fill="none" aria-hidden="true" {...props}>
      <rect x="2" y="2" width="60" height="60" rx="14" fill="#141821" stroke="#283042" strokeWidth="2" />
      <circle cx="30" cy="30" r="16" stroke="#7EA6F8" strokeWidth="2.4" />
      <path d="M42 42L51 51" stroke="#60A5FA" strokeWidth="3.2" strokeLinecap="round" />
      <path d="M24 24.5L35.5 22.5M24 24.5L32.5 36.5M35.5 22.5L32.5 36.5" stroke="#53617A" strokeWidth="1.8" strokeLinecap="round" />
      <circle cx="24" cy="24.5" r="3.4" fill="#0D0F14" stroke="#60A5FA" strokeWidth="2.2" />
      <circle cx="35.5" cy="22.5" r="3" fill="#818CF8" />
      <circle cx="32.5" cy="36.5" r="3" fill="#0D0F14" stroke="#94A3B8" strokeWidth="2" />
    </svg>
  );
}

export function IconFolder({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <path d="M2.5 5.5A1.5 1.5 0 0 1 4 4h3.4l1.6 1.8H16A1.5 1.5 0 0 1 17.5 7.3v7.2A1.5 1.5 0 0 1 16 16H4a1.5 1.5 0 0 1-1.5-1.5V5.5Z" />
    </svg>
  );
}

export function IconFile({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <path d="M5 2.5h6.5L15.5 6.5V16A1.5 1.5 0 0 1 14 17.5H6A1.5 1.5 0 0 1 4.5 16V4A1.5 1.5 0 0 1 6 2.5Z" />
      <path d="M11 2.5V7h4.5" />
    </svg>
  );
}

export function IconSearch({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <circle cx="9" cy="9" r="5.5" />
      <path d="M13.2 13.2 17 17" />
    </svg>
  );
}

export function IconGraph({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <circle cx="5" cy="5.5" r="2.2" />
      <circle cx="15" cy="5.5" r="2.2" />
      <circle cx="10" cy="14.5" r="2.2" />
      <path d="M7.1 6.2 12.8 5.8M6.2 7.4 8.9 12.5M13.8 7.4 11.1 12.5" />
    </svg>
  );
}

export function IconImpact({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <circle cx="10" cy="10" r="2.2" />
      <circle cx="10" cy="10" r="5.5" strokeDasharray="2.5 2.5" />
      <circle cx="10" cy="10" r="8.2" strokeOpacity="0.45" />
    </svg>
  );
}

export function IconShield({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <path d="M10 2.5 16.5 5v4.6c0 4-2.7 6.7-6.5 7.9-3.8-1.2-6.5-3.9-6.5-7.9V5L10 2.5Z" />
      <path d="m7.4 10 1.8 1.8 3.6-3.6" />
    </svg>
  );
}

export function IconCode({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <path d="m7 6.5-3.5 3.5L7 13.5M13 6.5l3.5 3.5L13 13.5M11.2 4.5 8.8 15.5" />
    </svg>
  );
}

export function IconPanelLeft({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <rect x="2.5" y="3.5" width="15" height="13" rx="2" />
      <path d="M7.5 3.5v13" />
    </svg>
  );
}

export function IconPanelRight({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <rect x="2.5" y="3.5" width="15" height="13" rx="2" />
      <path d="M12.5 3.5v13" />
    </svg>
  );
}

export function IconAlert({ size = 16, ...props }: IconProps) {
  return (
    <svg {...base(size)} {...props}>
      <path d="M10 3.2 17.2 16a1 1 0 0 1-.9 1.5H3.7a1 1 0 0 1-.9-1.5L10 3.2Z" />
      <path d="M10 8v3.6M10 14.3h.01" />
    </svg>
  );
}
