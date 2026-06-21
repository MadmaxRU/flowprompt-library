document.addEventListener("DOMContentLoaded", () => {
  if (window.lucide) window.lucide.createIcons();
  const button = document.querySelector("[data-copy-full]");
  const prompt = document.querySelector("#prompt-text");
  const toast = document.querySelector("#toast");
  if (!button || !prompt) return;

  button.addEventListener("click", async () => {
    await navigator.clipboard.writeText(prompt.textContent);
    toast.classList.add("is-visible");
    window.setTimeout(() => toast.classList.remove("is-visible"), 1800);
  });
});

