// The form demo at the top of the page. The HTML holds the finished result,
// so it still reads correctly if this script never runs.
{
  const form = document.getElementById('reader');
  const button = document.getElementById('run');
  const verdict = document.getElementById('verdict');
  const rows = [...form.querySelectorAll('tbody tr')];
  const result = verdict.textContent;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');

  const reset = () => {
    form.dataset.state = 'first';
    form.classList.remove('ran');
    rows.forEach(row => row.classList.remove('read'));
    verdict.textContent = 'The first pass has read the form. Did it get everything right?';
    button.textContent = 'Run the second pass';
    button.disabled = false;
  };

  const finish = () => {
    form.dataset.state = 'done';
    form.classList.add('ran');
    verdict.textContent = result;
    button.textContent = 'Start over';
    button.disabled = false;
  };

  const run = () => {
    if (calm.matches) return finish();
    form.dataset.state = 'reading';
    verdict.textContent = 'Reading the form again.';
    button.textContent = 'Reading';
    button.disabled = true;
    rows.forEach((row, i) => setTimeout(() => row.classList.add('read'), 260 * (i + 1)));
    setTimeout(finish, 2100);
  };

  button.hidden = false;
  button.addEventListener('click', () => (form.dataset.state === 'first' ? run() : reset()));
  reset();
}
