// Filter the design cards using the search field.
const searchForm = document.getElementById("searchForm");
const searchInput = document.getElementById("searchInput");
const designCards = document.querySelectorAll(".design-card");
const noResults = document.getElementById("noResults");

searchForm.addEventListener("submit", function (event) {
    event.preventDefault();
    const query = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;

    designCards.forEach(function (card) {
        const matches = card.innerText.toLowerCase().includes(query);
        card.hidden = !matches;
        if (matches) visibleCount += 1;
    });

    noResults.hidden = visibleCount !== 0;
});

// Toggle the sample like count on each design card.
document.querySelectorAll(".like-btn").forEach(function (button) {
    button.addEventListener("click", function () {
        const count = button.querySelector("span");
        const currentlyLiked = button.classList.toggle("liked");
        const currentLikes = Number(count.textContent);
        count.textContent = currentlyLiked ? currentLikes + 1 : currentLikes - 1;
        button.setAttribute("aria-pressed", String(currentlyLiked));
    });
});
