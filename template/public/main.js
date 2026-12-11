import WorkflowContainer from "./workflow.js"

// Figures are labeled in markdown with an id on their image, ![alt](src){#fig-name}, and referenced with an
// empty link, [](#fig-name), as LaTeX's \label and \ref are. Numbers follow the figures' order on the page, so
// moving a figure renumbers every reference to it. A figure holding a video is a Video, numbered apart from the
// Figures, since a reader looks for something to play rather than to view.
function labelFigures() {
  const labels = new Map();
  const counts = { Figure: 0, Video: 0 };
  document.querySelectorAll("article figure").forEach(figure => {
    const kind = figure.querySelector("video") ? "Video" : "Figure";
    const name = `${kind} ${++counts[kind]}`;
    const labeled = figure.querySelector("[id]");
    if (labeled) {
      // NB: on the figure, so that a reference scrolls to the whole figure rather than to its image.
      figure.id = labeled.id;
      labeled.removeAttribute("id");
      labels.set(figure.id, name);
    }

    const caption = figure.querySelector("figcaption");
    if (caption) {
      const label = document.createElement("span");
      label.className = "figure-label";
      label.textContent = `${name}. `;
      caption.prepend(label);
    }
  });

  document.querySelectorAll('article a[href^="#"]').forEach(link => {
    const name = labels.get(decodeURIComponent(link.hash.slice(1)));
    if (name && link.textContent.trim() === "")
      link.textContent = name;
  });
}

export default {
  iconLinks: [
    {
      icon: 'github',
      href: 'https://github.com/open-ephys/onix1-bonsai-docs',
      title: 'GitHub'
    },
    {
      icon: 'bluesky',
      href: 'https://bsky.app/profile/open-ephys.org',
      title: 'Bluesky'
    },
    {
      icon: 'discord',
      href: 'https://discord.gg/WXAx2URNQU',
      title: 'Discord'
    }
  ],
  start: () => {
      WorkflowContainer.init();
      labelFigures();

      // Neuropixels tabs list 1.0 before 2.0, but show 2.0 unless the URL selects a tab
      if (!new URLSearchParams(location.search).has('tabs')) {
        const np2Tab = document.querySelector('.tabGroup > ul > li > a[data-tab="np2"]');
        if (np2Tab) setTimeout(() => np2Tab.dispatchEvent(new CustomEvent('click', { bubbles: true })));
      }

      // Prevent .details-download links from toggling their parent <details>
      document.querySelectorAll('summary .details-download').forEach(link => {
        link.addEventListener('click', e => e.stopPropagation());
      });
  }
}
