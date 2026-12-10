// Ajustes generales del blog. Cambia aquí los textos y la suscripción.

export const LANGS = ['es', 'en', 'zh'] as const;
export type Lang = (typeof LANGS)[number];

// Autores del blog, en el orden de firma.
export const AUTHORS = [
  { given: 'Anastasio', family: 'Argüello', initials: 'A', orcid: '0000-0002-4426-0678' },
  { given: 'Antonio', family: 'Morales-delaNuez', initials: 'A', orcid: '0000-0002-0184-2037' },
  { given: 'Lorenzo E.', family: 'Hernández-Castellano', initials: 'LE', orcid: '0000-0003-2729-0434' },
  { given: 'Noemí', family: 'Castro', initials: 'N', orcid: '0000-0002-3026-2031' },
];

export const SITE = {
  title: 'Goat Science',
  author: AUTHORS.map((a) => `${a.given} ${a.family}`).join(', '),
  // Firma corta para citar: "Argüello A, Morales-delaNuez A, ..."
  citeAuthors: AUTHORS.map((a) => `${a.family} ${a.initials}`).join(', '),
  orcid: 'https://orcid.org/0000-0002-4426-0678',
};

// Licencia de los resúmenes (necesaria para Rogue Scholar).
export const LICENSE = {
  name: 'CC BY 4.0',
  url: 'https://creativecommons.org/licenses/by/4.0/',
};

// SUSCRIPCIÓN POR CORREO
// Por ahora la suscripción es manual: los lectores escriben a esta dirección
// y el boletín se envía a mano cada semana, siempre en copia oculta (CCO).
export const SUBSCRIBE_EMAIL = 'tacho@ulpgc.es';

// Direcciones de las páginas fijas en cada idioma.
export const ROUTES: Record<'archive' | 'about' | 'privacy', Record<Lang, string>> = {
  archive: { es: '/es/archivo/', en: '/en/archive/', zh: '/zh/archive/' },
  about: { es: '/es/acerca/', en: '/en/about/', zh: '/zh/about/' },
  privacy: { es: '/es/privacidad/', en: '/en/privacy/', zh: '/zh/privacy/' },
};

// Nombre de cada idioma en su propio idioma (para el selector).
export const LANG_NAMES: Record<Lang, string> = { es: 'Español', en: 'English', zh: '中文' };

// Página de inicio de cada idioma.
export const HOMES: Record<Lang, string> = { es: '/es/', en: '/en/', zh: '/zh/' };
