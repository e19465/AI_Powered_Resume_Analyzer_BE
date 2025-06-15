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

  // Add loading state to the "Try Again" button
  const tryAgainBtn = document.querySelector(".btn-secondary");
  if (tryAgainBtn) {
    tryAgainBtn.addEventListener("click", function () {
      this.disabled = true;
      this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Trying Again...';
    });
  }
});
