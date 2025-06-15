document.addEventListener("DOMContentLoaded", () => {
  // Add a simple animation to the error content when the page loads
  const errorContent = document.querySelector(".error-content");
  if (errorContent) {
    errorContent.style.opacity = "0";
    errorContent.style.transform = "translateY(20px)";
    errorContent.style.transition = "opacity 0.5s ease, transform 0.5s ease";

    // Trigger the animation after a short delay
    setTimeout(() => {
      errorContent.style.opacity = "1";
      errorContent.style.transform = "translateY(0)";
    }, 100);
  }
});
