'use strict';
const buttons = [...document.querySelectorAll('[data-lang]')];
function applyLanguage(language) {
  if (!Object.hasOwn(translations, language)) language = 'en';
  const content = translations[language];
  document.querySelectorAll('[data-i18n]').forEach(element => {
    element.textContent = content[element.dataset.i18n] ?? translations.en[element.dataset.i18n];
  });
  document.querySelectorAll('[data-label]').forEach(element => {
    element.setAttribute('aria-label', content[element.dataset.label]);
  });
  document.documentElement.lang = language;
  document.title = content.title;
  document.querySelector('meta[name="description"]').content = content.description;
  buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.lang === language)));
  try { localStorage.setItem('portfolio-language', language); } catch { /* preference storage is optional */ }
}
buttons.forEach(button => button.addEventListener('click', () => applyLanguage(button.dataset.lang)));
let preferred = 'en';
try { preferred = localStorage.getItem('portfolio-language') || 'en'; } catch { /* English fallback */ }
applyLanguage(preferred);
