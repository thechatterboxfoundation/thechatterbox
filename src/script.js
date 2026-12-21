(() => {
  const form = document.querySelector('#composer');
  if (form) {
    const note = form.querySelector('#note'), topic = form.querySelector('#topic'), status = document.querySelector('#draft-status');
    form.hidden = false;
    document.querySelectorAll('[data-topic]').forEach(link => link.addEventListener('click', () => {topic.value = link.dataset.topic;}));
    note.addEventListener('input', () => {note.setCustomValidity(''); status.textContent = '';});
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!note.value.trim()) {note.setCustomValidity('Please write a short message.'); note.reportValidity(); return;}
      const draft = document.createElement('a');
      draft.href = 'mailto:thechatterbox214@gmail.com?subject=' + encodeURIComponent('Chatterbox: ' + topic.value) + '&body=' + encodeURIComponent(note.value.trim());
      draft.hidden = true;
      document.body.append(draft);
      draft.click();
      draft.remove();
      status.textContent = 'If your email app did not open, copy your message and email the foundation directly. Nothing was sent by this site.';
    });
  }
  const band = document.querySelector('.event-band');
  if (band && 'IntersectionObserver' in window && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
    const stampThreshold = .80;
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && entry.intersectionRatio >= stampThreshold) {
        band.classList.add('stamp-once');
        observer.disconnect();
      }
    }, {threshold: stampThreshold});
    // Let the hero's second bubble settle before a visible ticket can stamp.
    window.setTimeout(() => observer.observe(band.querySelector('.event-ticket')), 1550);
  }
})();
