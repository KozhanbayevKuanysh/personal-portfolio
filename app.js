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

// Optional discovery feature: no persistent data or tracking.
const achievement = document.querySelector('#achievement');
function showAchievement() { if (!achievement.open) achievement.showModal(); }
let logoClicks = 0;
document.querySelector('.logo').addEventListener('click', () => {
  if (++logoClicks === 5) { logoClicks = 0; showAchievement(); }
});
document.querySelector('#surprise').addEventListener('click', showAchievement);
const header = document.querySelector('header');
function syncHeaderHeight() {
  document.documentElement.style.setProperty('--header-height', `${header.offsetHeight}px`);
  highlightSection();
}
const sectionLinks = [...document.querySelectorAll('nav a')];
function highlightSection() {
  let current = 'home';
  document.querySelectorAll('main section').forEach(section => {
    if (section.getBoundingClientRect().top <= header.getBoundingClientRect().bottom + 24) current = section.id;
  });
  // At the bottom, the last section may not reach the sticky header.
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  if (maxScroll > 0 && window.scrollY >= maxScroll - 2) current = 'contact';
  sectionLinks.forEach(link => {
    if (link.hash === '#' + current) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}
window.addEventListener('scroll', highlightSection, {passive:true});
highlightSection();

if ('ResizeObserver' in window) new ResizeObserver(syncHeaderHeight).observe(header);
window.addEventListener('resize', syncHeaderHeight);
syncHeaderHeight();
