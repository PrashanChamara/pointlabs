const root = document.documentElement;
const sidebar = document.querySelector('#sidebar');
const menuButton = document.querySelector('[data-menu-toggle]');
const closeButtons = document.querySelectorAll('[data-menu-close]');
const csrfToken = document.querySelector('meta[name="csrf-token"]')?.content;

if (csrfToken) {
  document.querySelectorAll('form').forEach((form) => {
    if ((form.method || 'get').toLowerCase() !== 'post' || form.querySelector('input[name="csrf_token"]')) return;
    const tokenField = document.createElement('input');
    tokenField.type = 'hidden';
    tokenField.name = 'csrf_token';
    tokenField.value = csrfToken;
    form.prepend(tokenField);
  });
}

document.querySelector('[data-theme-toggle]')?.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  root.dataset.theme = next;
  localStorage.setItem('pointlabs-theme', next);
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', next === 'dark' ? '#101512' : '#f4f7f3');
});

const closeMenu = () => {
  sidebar?.classList.remove('open');
  menuButton?.setAttribute('aria-expanded', 'false');
};

menuButton?.addEventListener('click', () => {
  const isOpen = sidebar?.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(Boolean(isOpen)));
});
closeButtons.forEach((button) => button.addEventListener('click', closeMenu));

document.addEventListener('click', (event) => {
  if (window.innerWidth <= 680 && sidebar?.classList.contains('open') && !sidebar.contains(event.target) && !menuButton?.contains(event.target)) closeMenu();
});
document.addEventListener('keydown', (event) => { if (event.key === 'Escape') closeMenu(); });
window.addEventListener('resize', () => { if (window.innerWidth > 680) closeMenu(); });
sidebar?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => { if (window.innerWidth <= 680) closeMenu(); }));

document.querySelectorAll('.nav-link').forEach((link) => {
  const target = new URL(link.href, window.location.origin).pathname;
  if (target === window.location.pathname) {
    link.classList.add('is-current');
    link.setAttribute('aria-current', 'page');
  }
});

const liveClock = document.querySelector('[data-live-clock]');
if (liveClock) {
  const renderClock = () => {
    const now = new Date();
    liveClock.dateTime = now.toISOString();
    liveClock.textContent = new Intl.DateTimeFormat(undefined, { weekday: 'short', hour: '2-digit', minute: '2-digit' }).format(now);
  };
  renderClock();
  window.setInterval(renderClock, 30_000);
}

const documentOwnerSelect = document.querySelector('.documents-layout select[name="employee_user_id"]');
if (documentOwnerSelect) {
  documentOwnerSelect.addEventListener('change', () => {
    window.location.assign(`${window.location.pathname}?employee_user_id=${encodeURIComponent(documentOwnerSelect.value)}`);
  });
}

const attendanceRequestType = document.querySelector('[data-attendance-request-type]');
const attendanceRequestFields = document.querySelector('[data-attendance-request-fields]');
if (attendanceRequestType && attendanceRequestFields) {
  const toggleAttendanceFields = () => {
    const selected = attendanceRequestType.options[attendanceRequestType.selectedIndex];
    const enabled = selected?.dataset.attendanceChange === 'true';
    attendanceRequestFields.hidden = !enabled;
    attendanceRequestFields.disabled = !enabled;
    attendanceRequestFields.querySelector('[data-attendance-required]')?.toggleAttribute('required', enabled);
  };
  attendanceRequestType.addEventListener('change', toggleAttendanceFields);
  toggleAttendanceFields();
}

document.querySelectorAll('[data-leave-request-form]').forEach((leaveRequestForm) => {
  const leaveType = leaveRequestForm.querySelector('[data-leave-type]');
  const endField = leaveRequestForm.querySelector('[data-end-date-field]');
  const startDate = leaveRequestForm.querySelector('[data-leave-start-date]');
  const endDate = leaveRequestForm.querySelector('[data-leave-end-date]');
  const halfDayHint = leaveRequestForm.querySelector('[data-half-day-hint]');
  const syncLeaveType = () => {
    const halfDay = ['am_half_day', 'pm_half_day'].includes(leaveType?.value);
    if (endField) endField.hidden = halfDay;
    if (endDate) {
      endDate.disabled = halfDay;
      endDate.required = !halfDay;
      if (halfDay && startDate?.value) endDate.value = startDate.value;
    }
    if (halfDayHint) halfDayHint.hidden = !halfDay;
  };
  leaveType?.addEventListener('change', syncLeaveType);
  startDate?.addEventListener('change', () => {
    if (['am_half_day', 'pm_half_day'].includes(leaveType?.value) && endDate) endDate.value = startDate.value;
  });
  syncLeaveType();
});
