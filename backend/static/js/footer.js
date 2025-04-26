document.addEventListener("DOMContentLoaded", () => {
  // Set current year in footer
  const yearSpan = document.querySelector(".footer p");
  if (yearSpan) {
    yearSpan.innerHTML = yearSpan.innerHTML.replace(
      "2024",
      new Date().getFullYear()
    );
  }
});
