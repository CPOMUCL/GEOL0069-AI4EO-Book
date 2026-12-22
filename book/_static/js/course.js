document.addEventListener('DOMContentLoaded', () => {
  const $ = s => document.querySelector(s);
  const all = s => Array.from(document.querySelectorAll(s));
  const root = document.documentElement;
  const theme = $('.mode');
  function setTheme(value) {
    root.dataset.theme = value;
    theme.querySelector('i').className = 'fa-solid fa-' + (value === 'dark' ? 'sun' : 'moon');
    theme.setAttribute('aria-pressed', value === 'dark');
  }
  setTheme(root.dataset.theme || 'light');
  theme.onclick = () => {
    setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
    localStorage.setItem('theme', root.dataset.theme);
  };
  const menu = $('.hamburger');
  menu.onclick = () => menu.setAttribute('aria-expanded', $('#navigation').classList.toggle('visible'));
  $('#navigation').onclick = () => {
    $('#navigation').classList.remove('visible');
    menu.setAttribute('aria-expanded', false);
  };
  const dialog = $('#lookup');
  const input = $('#lookup input');
  $('.find').onclick = () => { dialog.showModal(); input.focus(); input.select(); };
  $('.close-dialog').onclick = () => dialog.close();
  dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
  document.addEventListener('keydown', e => {
    if (e.key === '/' && !dialog.open && !e.ctrlKey && !e.metaKey &&
        !e.target.closest('input,textarea,[contenteditable]')) {
      e.preventDefault();
      $('.find').click();
    }
    if (e.key === 'Escape') $('#navigation').click();
  });
  input.oninput = () => {
    const terms = input.value.toLowerCase().trim().split(/\s+/);
    all('.matches a').forEach(a => {
      const label = (a.textContent + ' ' + a.dataset.topic).toLowerCase();
      a.hidden = !terms.every(term => label.includes(term));
    });
  };
  all('.gallery button').forEach((button, i, buttons) => {
    button.onclick = () => {
      const scenes = all('.scene');
      scenes.forEach((s, j) => {
        s.classList.toggle('selected', i === j);
        buttons[j].setAttribute('aria-pressed', i === j);
      });
      const {label, sensor, url} = scenes[i].dataset;
      $('.gallery b').textContent = label;
      $('.gallery small').textContent = sensor;
      $('.gallery a').href = url;
    };
  });
  function layout(list) {
    $('.cards').classList.toggle('listed', list);
    all('.switcher button').forEach((b,i) => b.setAttribute('aria-pressed', list === Boolean(i)));
  }
  if ($('.cards')) {
    layout(localStorage.getItem('course-layout') === 'list');
    all('.switcher button').forEach((b,i) => b.onclick = () => {
      layout(Boolean(i));
      localStorage.setItem('course-layout', i ? 'list' : 'grid');
    });
    if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
  }
  const sidebar = $('.weeks > details');
  if (sidebar) {
    const narrow = matchMedia('(max-width: 900px)');
    const fold = () => { sidebar.open = !narrow.matches; };
    narrow.addEventListener('change', fold);
    fold();
  }
});
