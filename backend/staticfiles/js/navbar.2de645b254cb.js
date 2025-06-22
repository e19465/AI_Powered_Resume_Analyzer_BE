document.addEventListener("DOMContentLoaded", () => {
  // Add scroll-based navbar background
  const navbar = document.querySelector(".navbar");
  window.addEventListener("scroll", () => {
    if (window.scrollY > 50) {
      navbar.style.backgroundColor = "rgba(255, 255, 255, 0.95)";
      navbar.style.backdropFilter = "blur(10px)";
    } else {
      navbar.style.backgroundColor = "var(--card-background)";
      navbar.style.backdropFilter = "none";
    }
  });
});
