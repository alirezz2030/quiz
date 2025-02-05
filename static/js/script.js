
document.addEventListener('DOMContentLoaded', function() {
  // Example: Add a simple click event to all buttons with class 'btn'
  const buttons = document.querySelectorAll('.btn');
  buttons.forEach(btn => {
    btn.addEventListener('click', function() {
      // Simple animation or action can go here
      console.log('Button clicked!');
    });
  });
});
