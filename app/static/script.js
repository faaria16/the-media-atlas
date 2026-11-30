// ----------------------------------------
// THE MEDIA ATLAS - SEARCH FUNCTIONALITY
// ----------------------------------------

const searchInput = document.getElementById("searchInput");
const searchButton = document.getElementById("searchButton");
const clearSearchButton = document.getElementById("clearSearchButton");
const algorithmSelect = document.getElementById("algorithmSelect");
const algorithmDropdown = document.getElementById("algorithmDropdown");
const algorithmDropdownTrigger = document.getElementById("algorithmDropdownTrigger");
const algorithmDropdownMenu = document.getElementById("algorithmDropdownMenu");
const selectedAlgorithmName = document.getElementById("selectedAlgorithmName");
const selectedAlgorithmComplexity = document.getElementById("selectedAlgorithmComplexity");
const algorithmOptions = document.querySelectorAll(".algorithm-option");
const matchModeSelect = document.getElementById("matchModeSelect");
const matchModeGroup = document.getElementById("matchModeGroup");
const resultsContainer = document.getElementById("resultsContainer");
const resultsTitle = document.getElementById("resultsTitle");
const matchCount = document.getElementById("matchCount");
const algorithmStat = document.getElementById("algorithmStat");
const operationsCount = document.getElementById("operationsCount");
const displayCount = document.getElementById("displayCount");
const displayDetail = document.getElementById("displayDetail");


// ----------------------------------------
// CUSTOM ALGORITHM DROPDOWN
// ----------------------------------------

function closeAlgorithmDropdown() {
    algorithmDropdownMenu.hidden = true;
    algorithmDropdownTrigger.setAttribute("aria-expanded", "false");
}

algorithmDropdownTrigger.addEventListener("click", () => {
    const isOpen = !algorithmDropdownMenu.hidden;

    algorithmDropdownMenu.hidden = isOpen;
    algorithmDropdownTrigger.setAttribute("aria-expanded", String(!isOpen));
});

algorithmOptions.forEach(option => {
    option.addEventListener("click", () => {
        const algorithm = option.dataset.algorithm;

        const algorithmDetails = {
            inverted_index: { name: "Inverted Index", complexity: "O(P)" },
            linear: { name: "Linear Search", complexity: "O(N)" },
            binary: { name: "Binary Search", complexity: "O(log N)" },
            hash: { name: "Hash Search", complexity: "O(1) avg." }
        };

        algorithmSelect.value = algorithm;

        selectedAlgorithmName.textContent =
            algorithmDetails[algorithm].name;

        selectedAlgorithmComplexity.textContent =
            algorithmDetails[algorithm].complexity;

        algorithmOptions.forEach(item => {
            const isActive = item === option;
            item.classList.toggle("active", isActive);
            item.setAttribute("aria-pressed", String(isActive));
        });

        closeAlgorithmDropdown();
        toggleMatchMode();
    });
});

document.addEventListener("click", event => {
    if (!algorithmDropdown.contains(event.target)) {
        closeAlgorithmDropdown();
    }
});

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeAlgorithmDropdown();
    }
});


// ----------------------------------------
// TOGGLE OR/AND OPTION
// ----------------------------------------

const matchModeButtons = document.querySelectorAll(
    ".match-mode-toggle button"
);

function setMatchMode(mode) {
    matchModeSelect.value = mode;

    matchModeButtons.forEach(button => {
        const isActive = button.dataset.mode === mode;

        button.classList.toggle("active", isActive);
        button.setAttribute("aria-pressed", String(isActive));
    });
}

matchModeButtons.forEach(button => {
    button.addEventListener("click", () => {
        setMatchMode(button.dataset.mode);
    });
});

function toggleMatchMode() {
    const isInvertedIndex = algorithmSelect.value === "inverted_index";

    matchModeGroup.style.display = isInvertedIndex ? "flex" : "none";

    if (!isInvertedIndex) {
        setMatchMode("OR");
    }
}

toggleMatchMode();

// ----------------------------------------
// SEARCH MOVIES
// ----------------------------------------

async function searchMovies() {

    const query = searchInput.value.trim();

    if (!query) {
        resultsTitle.textContent = "";
        matchCount.textContent = "0";
        algorithmStat.textContent = "-";
        operationsCount.textContent = "0";
        displayCount.textContent = "0";
        displayDetail.textContent = "";

        resultsContainer.innerHTML = `
            <div class="message error-message">
                Please enter a movie title or keyword.
            </div>
        `;
        return;
    }

    const algorithm = algorithmSelect.value;
    const matchMode = matchModeSelect.value;

    resultsContainer.innerHTML = `
        <div class="message">
            Searching movies...
        </div>
    `;

    resultsTitle.textContent = "Search Results";

    searchButton.disabled = true;
    searchButton.textContent = "Searching...";

    try {

        const params = new URLSearchParams({
            q: query,
            algorithm: algorithm,
            match_mode: matchMode
        });

        const response = await fetch(`/search?${params.toString()}`);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        displayResults(data);

    } catch (error) {

        resultsContainer.innerHTML = `
            <div class="message error-message">
                ${escapeHTML(error.message)}
            </div>
        `;

        resultsTitle.textContent = "Search Results";

    } finally {

        searchButton.disabled = false;
        searchButton.textContent = "Search";

    }
}


// ----------------------------------------
// DISPLAY SEARCH RESULTS
// ----------------------------------------


function displayResults(data) {
    resultsTitle.textContent = `Results for "${data.query}"`;

    // Matches found
    matchCount.textContent = data.total_results;

    // Algorithm used
    const algorithmNames = {
        linear: "Linear Search",
        binary: "Binary Search",
        hash: "Hash Search",
        inverted_index: "Inverted Index"
    };

    let algorithmLabel = algorithmNames[data.algorithm] || data.algorithm;

    if (data.algorithm === "inverted_index") {
        algorithmLabel += ` (${data.match_mode || "OR"})`;
    }

    algorithmStat.textContent = algorithmLabel;

    // Operations performed
    operationsCount.textContent =
        data.operations !== null && data.operations !== undefined
            ? data.operations
            : "N/A";

    // Results displayed
    displayCount.textContent = data.results.length;
    displayDetail.textContent = `of ${data.total_results} matches`;

    // Clear previous results
    resultsContainer.innerHTML = "";

    if (data.results.length === 0) {
        resultsContainer.innerHTML =
            '<p class="message">No movies found. Try another search.</p>';
        return;
    }

    // Create sorting controls
    const sortContainer = document.createElement("div");
    sortContainer.className = "sort-container";

    const sortLabel = document.createElement("label");
    sortLabel.textContent = "Sort by ";
    sortLabel.htmlFor = "sortSelect";

    const sortSelect = document.createElement("select");
    sortSelect.id = "sortSelect";
    sortSelect.className = "sort-select";

    const sortOptions = [
        { value: "relevance", label: "Relevance" },
        { value: "rating_desc", label: "Rating - Highest" },
        { value: "rating_asc", label: "Rating - Lowest" },
        { value: "popularity_desc", label: "Popularity - Highest" },
        { value: "title_asc", label: "Title - A to Z" },
        { value: "title_desc", label: "Title - Z to A" },
        { value: "year_desc", label: "Release Year - Newest" },
        { value: "year_asc", label: "Release Year - Oldest" }
    ];

    sortOptions.forEach(option => {
        const optionElement = document.createElement("option");
        optionElement.value = option.value;
        optionElement.textContent = option.label;
        sortSelect.appendChild(optionElement);
    });

    sortContainer.appendChild(sortLabel);
    sortContainer.appendChild(sortSelect);

    // Create movie grid
    const movieGrid = document.createElement("div");
    movieGrid.className = "movie-grid";

    data.results.forEach(item => {
        const movie = item.movie || item;
        const score = item.score;

        const card = document.createElement("div");
        card.className = "movie-card";

        // Poster
        const poster = document.createElement("img");
        poster.className = "movie-poster";

        if (movie.poster_path) {
            poster.src = `https://image.tmdb.org/t/p/w500${movie.poster_path}`;
            poster.alt = `${movie.title} poster`;
        } else {
            poster.alt = `Poster unavailable for ${movie.title}`;
        }

        poster.loading = "lazy";

        // Movie information
        const movieInfo = document.createElement("div");
        movieInfo.className = "movie-info";

        const title = document.createElement("h3");
        title.className = "movie-title";
        title.textContent = movie.title;

        const meta = document.createElement("div");
        meta.className = "movie-meta";

        const year = movie.release_date
            ? movie.release_date.substring(0, 4)
            : "Unknown year";

        meta.textContent = `${year} \u2022 \u2605 ${movie.vote_average ?? "N/A"}`;

        movieInfo.appendChild(title);
        movieInfo.appendChild(meta);

        if (score !== undefined) {
            const scoreElement = document.createElement("div");
            scoreElement.className = "movie-score";
            scoreElement.textContent = `Relevance: ${(score * 100).toFixed(2)}%`;
            movieInfo.appendChild(scoreElement);
        }

        card.appendChild(poster);
        card.appendChild(movieInfo);

        // Open spotlight on hover
        card.addEventListener("click", () => {
            if (document.querySelector(".movie-spotlight")) {
                return;
            }

            const spotlight = document.createElement("div");
            spotlight.className = "movie-spotlight";

            // Spotlight card
            const spotlightCard = document.createElement("div");
            spotlightCard.className = "spotlight-card";

            // Large poster
            const spotlightPoster = document.createElement("img");
            spotlightPoster.className = "spotlight-poster";

            if (movie.poster_path) {
                spotlightPoster.src =
                    `https://image.tmdb.org/t/p/w500${movie.poster_path}`;
                spotlightPoster.alt = `${movie.title} poster`;
            } else {
                spotlightPoster.alt =
                    `Poster unavailable for ${movie.title}`;
            }

            // Spotlight content
            const spotlightContent = document.createElement("div");
            spotlightContent.className = "spotlight-content";

            const spotlightTitle = document.createElement("h2");
            spotlightTitle.textContent = movie.title;

            const spotlightMeta = document.createElement("p");
            spotlightMeta.className = "spotlight-meta";
            spotlightMeta.textContent =
                `${year} \u2022 \u2605 ${movie.vote_average ?? "N/A"}`;

            const spotlightSynopsisHeading = document.createElement("h3");
            spotlightSynopsisHeading.textContent = "Synopsis";

            const spotlightSynopsis = document.createElement("p");
            spotlightSynopsis.className = "spotlight-synopsis";
            spotlightSynopsis.textContent =
                movie.overview || "No synopsis available.";

            spotlightContent.appendChild(spotlightTitle);
            spotlightContent.appendChild(spotlightMeta);

            if (score !== undefined) {
                const spotlightScore = document.createElement("p");
                spotlightScore.className = "spotlight-score";
                spotlightScore.textContent =
                    `Relevance: ${(score * 100).toFixed(2)}%`;
                spotlightContent.appendChild(spotlightScore);
            }

            spotlightContent.appendChild(spotlightSynopsisHeading);
            spotlightContent.appendChild(spotlightSynopsis);

            spotlightCard.appendChild(spotlightPoster);
            spotlightCard.appendChild(spotlightContent);
            spotlight.appendChild(spotlightCard);

            document.body.appendChild(spotlight);

            // Close on backdrop click
            spotlight.addEventListener("click", event => {
                if (event.target === spotlight) {
                    spotlight.remove();
                }
            });

            // Close on Escape
            const closeOnEscape = event => {
                if (event.key === "Escape") {
                    spotlight.remove();
                    document.removeEventListener("keydown", closeOnEscape);
                }
            };

            document.addEventListener("keydown", closeOnEscape);

            // Clean up Escape listener if spotlight is removed
            const observer = new MutationObserver(() => {
                if (!document.body.contains(spotlight)) {
                    document.removeEventListener("keydown", closeOnEscape);
                    observer.disconnect();
                }
            });

            observer.observe(document.body, {
                childList: true
            });
        });

        movieGrid.appendChild(card);
    });

    // Sorting logic
function sortMovies(sortType) {
    const cards = Array.from(movieGrid.children);

    cards.sort((a, b) => {
        const movieA = a.movieData;
        const movieB = b.movieData;

        switch (sortType) {
            case "rating_desc":
                return (movieB.vote_average ?? 0) -
                       (movieA.vote_average ?? 0);

            case "rating_asc":
                return (movieA.vote_average ?? 0) -
                       (movieB.vote_average ?? 0);

            case "popularity_desc":
                return (movieB.popularity ?? 0) -
                       (movieA.popularity ?? 0);

            case "title_asc":
                return movieA.title.localeCompare(movieB.title);

            case "title_desc":
                return movieB.title.localeCompare(movieA.title);

            case "year_desc":
                return (parseInt(movieB.release_date) || 0) -
                       (parseInt(movieA.release_date) || 0);

            case "year_asc":
                return (parseInt(movieA.release_date) || 0) -
                       (parseInt(movieB.release_date) || 0);

            case "relevance":
            default:
                return (b.score ?? 0) - (a.score ?? 0);
        }
    });

    cards.forEach(card => movieGrid.appendChild(card));
}

// Store movie data on each card for sorting
Array.from(movieGrid.children).forEach((card, index) => {
    card.movieData = data.results[index].movie || data.results[index];
    card.score = data.results[index].score;
});

// Default sorting
sortSelect.addEventListener("change", () => {
    sortMovies(sortSelect.value);
});

// Add sorting controls and grid
resultsContainer.appendChild(sortContainer);
resultsContainer.appendChild(movieGrid);
}


// ----------------------------------------
// HTML ESCAPING FOR ERROR MESSAGES
// ----------------------------------------

function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, character => {

        const replacements = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        };

        return replacements[character];

    });
}

// ----------------------------------------
// CLEAR SEARCH INPUT
// ----------------------------------------

function updateClearSearchButton() {
    clearSearchButton.hidden = searchInput.value.length === 0;
}

searchInput.addEventListener("input", updateClearSearchButton);
updateClearSearchButton();

clearSearchButton.addEventListener("click", () => {
    searchInput.value = "";
    updateClearSearchButton();
    searchInput.focus();
});

// ----------------------------------------
// EVENT LISTENERS
// ----------------------------------------

searchButton.addEventListener("click", searchMovies);

searchInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter") {
        searchMovies();
    }

});
