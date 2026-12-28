// Menu, drop-down and pause button. You should not need to edit this file.
const open = document.querySelector('.open'), menu = document.getElementById('menu'), sub = document.querySelector('.sub'), still = document.querySelector('.still');
const set = (b, on) => b.setAttribute('aria-expanded', on), isOn = b => b.getAttribute('aria-expanded') === 'true';
open.onclick = () => { set(open, !isOn(open)); menu.classList.toggle('on', isOn(open)); };
if (sub) {
  const b = sub.querySelector('button');
  b.onclick = e => set(b, e.pointerType === 'mouse' || !isOn(b));
  sub.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') setTimeout(() => sub.matches(':hover') && set(b, true), 90); });
  sub.addEventListener('pointerleave', () => set(b, false));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') set(b, false); });
  document.addEventListener('click', e => { if (!sub.contains(e.target)) set(b, false); });
}
const pause = on => { document.body.classList.toggle('still', on); still.setAttribute('aria-pressed', on); still.textContent = on ? 'Play motion' : 'Pause motion'; };
try { if (localStorage.getItem('still') === '1') pause(true); } catch (e) {}
still.onclick = () => { const on = !document.body.classList.contains('still'); pause(on); try { localStorage.setItem('still', on ? '1' : '0'); } catch (e) {} };
