const catalog = document.querySelector('#apps');
const dialog = document.querySelector('dialog');
const slide = dialog.querySelector('#slide');
const heading = dialog.querySelector('#gallery-name');
let images = [], index = 0, touchX = null;

function showImage(position) {
  index = (position + images.length) % images.length;
  slide.src = images[index].src;
  slide.alt = images[index].alt;
  dialog.querySelector('#count').textContent = (index + 1) + ' / ' + images.length;
}

catalog.addEventListener('click', event => {
  const link = event.target.closest('.previews a') ||
    event.target.closest('.open-gallery')?.closest('article').querySelector('.previews a');
  if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  const article = link.closest('article');
  images = [...article.querySelectorAll('.previews img')];
  heading.textContent = article.querySelector('h2').textContent;
  showImage(images.indexOf(link.querySelector('img')));
  dialog.showModal();
});

dialog.querySelector('#prev').onclick = () => showImage(index - 1);
dialog.querySelector('#next').onclick = () => showImage(index + 1);
dialog.querySelector('#close').onclick = () => dialog.close();
dialog.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft') showImage(index - 1);
  if (event.key === 'ArrowRight') showImage(index + 1);
});
slide.addEventListener('touchstart', e => { touchX = e.touches[0].clientX; });
slide.addEventListener('touchend', e => {
  const dx = e.changedTouches[0].clientX - touchX;
  if (touchX !== null && Math.abs(dx) > 45) showImage(index - Math.sign(dx));
  touchX = null;
});

// The studio catalog is the source of truth. Keep the rendered copy if it is unreachable.
async function updateListings() {
  const response = await fetch('https://pushpopgames.com/apps/', {cache: 'no-cache'});
  if (!response.ok) return;
  const source = new DOMParser().parseFromString(await response.text(), 'text/html');
  const latest = source.querySelector('#apps');
  if (latest?.dataset.layout === catalog.dataset.layout && latest.querySelector('article') && !catalog.isEqualNode(latest)) {
    catalog.replaceChildren(...latest.children);
  }
}
if (location.hostname === 'pushpopapps.com' || location.hostname === 'www.pushpopapps.com') {
  updateListings().catch(() => {});
}
