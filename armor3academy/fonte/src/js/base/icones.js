/* Ícones que aparecem ao lado do texto durante a rolagem. */
var IC={
people:'<circle cx="40" cy="44" r="11"/><circle cx="80" cy="44" r="11"/><circle cx="60" cy="60" r="8"/><path d="M20 98c0-16 9-26 20-26s20 10 20 26M60 98c0-16 9-26 20-26s20 10 20 26M46 98c0-11 6-18 14-18s14 7 14 18"/>',
book:'<path d="M14 36c16-6 32-4 46 8 14-12 30-14 46-8v58c-16-6-32-4-46 8-14-12-30-14-46-8Z"/><path d="M60 44v58"/><path d="M26 52c9-2 17-1 24 3M26 64c9-2 17-1 24 3M70 55c7-4 15-5 24-3M70 67c7-4 15-5 24-3"/>',
steps:'<path d="M18 98h26V78h22V58h22V38h16"/><circle cx="96" cy="28" r="7"/><path d="M30 98V86M54 78V66M76 58V46"/>',
calendar:'<rect x="18" y="28" width="84" height="72" rx="10"/><path d="M18 48h84M40 18v18M80 18v18"/><circle cx="42" cy="66" r="4"/><circle cx="60" cy="66" r="4"/><circle cx="78" cy="66" r="4"/><circle cx="42" cy="84" r="4"/><circle cx="60" cy="84" r="4"/>',
hands:'<path d="M10 62l20-20 22 8 12-6 22 8 24 10"/><path d="M30 42 18 76M96 52l14 26"/><path d="M40 66l12 12c4 4 9 4 12 0l18-18M48 82l8 8M58 74l10 10M66 66l10 10"/>',
question:'<circle cx="60" cy="60" r="44"/><path d="M46 48c0-9 6-14 14-14s14 5 14 13c0 11-14 11-14 23"/><circle cx="60" cy="84" r="3" fill="currentColor"/>',
compass:'<circle cx="60" cy="60" r="44"/><path d="M78 42 66 66 42 78 54 54Z"/><circle cx="60" cy="60" r="3" fill="currentColor"/>',
shield:'<path d="M60 14 96 27v29c0 24-15 40-36 50-21-10-36-26-36-50V27Z"/><path d="M44 60l11 11 21-22"/>',
house:'<path d="M18 58 60 22l42 36"/><path d="M28 50v50h64V50"/><path d="M50 100V74h20v26"/>',
briefcase:'<rect x="16" y="38" width="88" height="60" rx="10"/><path d="M44 38V28a6 6 0 0 1 6-6h20a6 6 0 0 1 6 6v10M16 62h88"/><path d="M54 62v8h12v-8"/>',
ladder:'<path d="M38 104 52 16M82 104 68 16M42 84h36M45 64h30M48 44h24M50 28h20"/>',
library:'<path d="M18 100h84M24 100V40M40 100V40M56 100V40M72 100V48M88 100V48"/><path d="M14 40l40-20 40 20"/><path d="M68 48h24"/>',
globe:'<circle cx="60" cy="60" r="44"/><path d="M16 60h88M60 16c14 14 14 74 0 88M60 16c-14 14-14 74 0 88"/>',
mail:'<rect x="14" y="30" width="92" height="62" rx="10"/><path d="m16 34 44 32 44-32"/>',
scale:'<path d="M60 18v84M36 102h48M24 34h72"/><path d="M24 34 12 62h24ZM96 34 84 62h24Z"/>',
play:'<rect x="12" y="24" width="96" height="70" rx="14"/><path d="M50 44v30l26-15Z" fill="currentColor"/>',
card:'<rect x="12" y="30" width="96" height="62" rx="10"/><path d="M12 48h96M24 76h24"/>'
};
function icon(k){return '<svg viewBox="0 0 120 120" fill="none" stroke="#F7F4EE" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" style="color:#B9975B">'+(IC[k]||'')+'</svg>'}
