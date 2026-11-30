/* =========================================================
   THE MEDIA ATLAS
   Educational Algorithm Visualizations
   ========================================================= */

document.addEventListener("DOMContentLoaded", () => {
    initializeNavigation();
    initializeLinearSearchDemo();
    initializeBinarySearchDemo();
    initializeHashSearchDemo();
    initializeInvertedIndexDemo();
    initializeFullSortingDemo();
    initializeTopKHeapDemo();
});


/* =========================================================
   SHARED HELPERS
   ========================================================= */

function createElement(tag, className, text = "") {
    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    if (text !== "") {
        element.textContent = text;
    }

    return element;
}

function showDemoMessage(container, message) {
    if (!container) return;

    let output = container.querySelector(".demo-live-message");

    if (!output) {
        output = createElement("p", "demo-live-message");
        output.setAttribute("aria-live", "polite");
        container.appendChild(output);
    }

    output.textContent = message;
}

function findDemoContainer(id) {
    return document.getElementById(id);
}


/* =========================================================
   NAVIGATION
   ========================================================= */

function initializeNavigation() {
    const currentPath = window.location.pathname;

    document.querySelectorAll(".main-nav a").forEach(link => {
        const linkPath = new URL(link.href, window.location.href).pathname;

        if (linkPath === currentPath) {
            link.classList.add("active");
        }
    });

    const launchButton = document.getElementById("launch-search-button");

    if (launchButton) {
        launchButton.href = "http://127.0.0.1:5000";
    }
}


/* =========================================================
   LINEAR SEARCH
   ========================================================= */

function initializeLinearSearchDemo() {
    const container = findDemoContainer("linear-search-demo");
    if (!container) return;

    const movies = [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "The Prestige",
        "Dunkirk",
        "Tenet"
    ];

    let currentIndex = 0;
    let matches = [];
    let query = "";

    const input = container.querySelector("[data-search-input]");
    const startButton = container.querySelector("[data-start]");
    const nextButton = container.querySelector("[data-next]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");

    if (!input || !startButton || !nextButton || !resetButton || !list || !status) return;

    function render() {
        list.replaceChildren();

        movies.forEach((movie, index) => {
            const item = createElement("div", "visual-item", movie);

            if (index < currentIndex) item.classList.add("visited");
            if (index === currentIndex) item.classList.add("current");
            if (matches.includes(index)) item.classList.add("found");

            list.appendChild(item);
        });
    }

    function reset() {
        currentIndex = 0;
        matches = [];
        query = "";
        input.value = "";
        nextButton.disabled = true;
        status.textContent = "Enter a title fragment and start the search.";
        render();
    }

    startButton.addEventListener("click", () => {
        query = input.value.trim().toLowerCase();

        if (!query) {
            status.textContent = "Please enter a search term.";
            return;
        }

        currentIndex = 0;
        matches = [];
        nextButton.disabled = false;
        status.textContent = "Search started. Inspect the current movie.";
        render();
    });

    nextButton.addEventListener("click", () => {
        if (!query || currentIndex >= movies.length) return;

        if (movies[currentIndex].toLowerCase().includes(query)) {
            matches.push(currentIndex);
        }

        currentIndex++;
        render();

        if (currentIndex >= movies.length) {
            nextButton.disabled = true;
            status.textContent = `Search complete. ${matches.length} matching movie(s) found.`;
        } else {
            status.textContent = `Checked ${currentIndex} of ${movies.length} movies.`;
        }
    });

    resetButton.addEventListener("click", reset);

    reset();
}


/* =========================================================
   BINARY SEARCH
   ========================================================= */

function initializeBinarySearchDemo() {
    const container = findDemoContainer("binary-search-demo");
    if (!container) return;

    const movies = [
        "Dunkirk",
        "Inception",
        "Interstellar",
        "Tenet",
        "The Dark Knight",
        "The Prestige"
    ];

    let low = 0;
    let high = movies.length - 1;
    let found = false;
    let target = "";

    const input = container.querySelector("[data-search-input]");
    const startButton = container.querySelector("[data-start]");
    const nextButton = container.querySelector("[data-next]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");

    if (!input || !startButton || !nextButton || !resetButton || !list || !status) return;

    function render(mid = -1) {
        list.replaceChildren();

        movies.forEach((movie, index) => {
            const item = createElement("div", "visual-item", movie);

            if (index < low || index > high) item.classList.add("eliminated");
            if (index === mid) item.classList.add(found ? "found" : "current");

            list.appendChild(item);
        });
    }

    startButton.addEventListener("click", () => {
        target = input.value.trim();

        if (!target) {
            status.textContent = "Please enter an exact movie title.";
            return;
        }

        low = 0;
        high = movies.length - 1;
        found = false;
        nextButton.disabled = false;

        status.textContent = "Binary search started.";
        render();
    });

    nextButton.addEventListener("click", () => {
        if (!target || low > high || found) return;

        const mid = Math.floor((low + high) / 2);
        const comparison = movies[mid].localeCompare(target, undefined, {
            sensitivity: "base"
        });

        if (comparison === 0) {
            found = true;
            nextButton.disabled = true;
            status.textContent = `Found "${movies[mid]}" at index ${mid}.`;
        } else if (comparison < 0) {
            low = mid + 1;
            status.textContent = `${movies[mid]} comes before the target. Search the right half.`;
        } else {
            high = mid - 1;
            status.textContent = `${movies[mid]} comes after the target. Search the left half.`;
        }

        render(mid);

        if (low > high && !found) {
            nextButton.disabled = true;
            status.textContent = `"${target}" was not found.`;
        }
    });

    resetButton.addEventListener("click", () => {
        low = 0;
        high = movies.length - 1;
        found = false;
        target = "";
        input.value = "";
        nextButton.disabled = true;
        status.textContent = "Enter an exact title to begin.";
        render();
    });

    nextButton.disabled = true;
    render();
}


/* =========================================================
   HASH SEARCH
   ========================================================= */

function initializeHashSearchDemo() {
    const container = findDemoContainer("hash-search-demo");
    if (!container) return;

    const movies = [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "The Prestige",
        "Dunkirk",
        "Tenet"
    ];

    const hashTable = new Map();

    movies.forEach((movie, index) => {
        hashTable.set(movie.toLowerCase(), {
            movie,
            index
        });
    });

    const input = container.querySelector("[data-search-input]");
    const searchButton = container.querySelector("[data-start]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");

    if (!input || !searchButton || !resetButton || !list || !status) return;

    function render(foundIndex = -1) {
        list.replaceChildren();

        movies.forEach((movie, index) => {
            const item = createElement("div", "visual-item", movie);

            if (index === foundIndex) item.classList.add("found");

            list.appendChild(item);
        });
    }

    searchButton.addEventListener("click", () => {
        const query = input.value.trim().toLowerCase();

        if (!query) {
            status.textContent = "Please enter an exact movie title.";
            return;
        }

        const result = hashTable.get(query);

        if (result) {
            render(result.index);
            status.textContent = `Found "${result.movie}" at original index ${result.index}. One hash-table lookup was performed.`;
        } else {
            render();
            status.textContent = "No exact title match found in the hash table.";
        }
    });

    resetButton.addEventListener("click", () => {
        input.value = "";
        render();
        status.textContent = "Enter an exact title to look it up.";
    });

    render();
}


/* =========================================================
   INVERTED INDEX
   ========================================================= */

function initializeInvertedIndexDemo() {
    const container = findDemoContainer("inverted-index-demo");
    if (!container) return;

    const movies = [
        {
            title: "The Dark Knight",
            overview: "A masked hero protects Gotham City."
        },
        {
            title: "The Prestige",
            overview: "Two rival magicians compete."
        },
        {
            title: "Interstellar",
            overview: "Explorers travel through space."
        },
        {
            title: "Inception",
            overview: "A team enters dreams."
        },
        {
            title: "The Batman",
            overview: "A detective investigates crime in Gotham."
        }
    ];

    const index = new Map();

    movies.forEach((movie, movieIndex) => {
        const words = `${movie.title} ${movie.overview}`
            .toLowerCase()
            .match(/[a-z0-9]+/g) || [];

        new Set(words).forEach(word => {
            if (!index.has(word)) index.set(word, new Set());
            index.get(word).add(movieIndex);
        });
    });

    const input = container.querySelector("[data-search-input]");
    const searchButton = container.querySelector("[data-start]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");
    const modeControl = container.querySelector("[data-match-mode]");

    if (!input || !searchButton || !resetButton || !list || !status) return;

    function render(matches = []) {
        list.replaceChildren();

        movies.forEach((movie, movieIndex) => {
            const item = createElement("div", "visual-item", movie.title);

            if (matches.includes(movieIndex)) item.classList.add("found");

            list.appendChild(item);
        });
    }

    searchButton.addEventListener("click", () => {
        const words = input.value.toLowerCase().match(/[a-z0-9]+/g) || [];

        if (!words.length) {
            status.textContent = "Please enter one or more search terms.";
            return;
        }

        const mode = modeControl ? modeControl.value : "AND";

        const postingLists = words.map(word => index.get(word) || new Set());

        let matches;

        if (mode === "OR") {
            const combined = new Set();
            postingLists.forEach(posting => {
                posting.forEach(id => combined.add(id));
            });
            matches = [...combined];
        } else {
            matches = [...postingLists[0]].filter(id =>
                postingLists.every(posting => posting.has(id))
            );
        }

        render(matches);
        status.textContent = `${matches.length} movie(s) matched using ${mode} matching.`;
    });

    resetButton.addEventListener("click", () => {
        input.value = "";
        render();
        status.textContent = "Enter keywords to search the inverted index.";
    });

    render();
}


/* =========================================================
   FULL SORTING
   ========================================================= */

function initializeFullSortingDemo() {
    const container = findDemoContainer("full-sorting-demo");
    if (!container) return;

    const movies = [
        { title: "Interstellar", score: 82 },
        { title: "Inception", score: 96 },
        { title: "Tenet", score: 75 },
        { title: "The Prestige", score: 88 },
        { title: "Dunkirk", score: 79 }
    ];

    const sortButton = container.querySelector("[data-start]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");

    if (!sortButton || !resetButton || !list || !status) return;

    function render(items, sorted = false) {
        list.replaceChildren();

        items.forEach((movie, index) => {
            const item = createElement("div", "visual-item");
            const title = createElement("span", "", movie.title);
            const score = createElement("strong", "", movie.score.toString());

            item.append(title, score);

            if (sorted) item.classList.add("found");

            list.appendChild(item);
        });
    }

    sortButton.addEventListener("click", () => {
        const sortedMovies = [...movies].sort((a, b) => b.score - a.score);
        render(sortedMovies, true);
        status.textContent = "All movies were scored and sorted in descending order.";
    });

    resetButton.addEventListener("click", () => {
        render(movies);
        status.textContent = "Original unsorted collection restored.";
    });

    render(movies);
}


/* =========================================================
   TOP-K HEAP
   ========================================================= */

function initializeTopKHeapDemo() {
    const container = findDemoContainer("top-k-heap-demo");
    if (!container) return;

    const movies = [
        { title: "Interstellar", score: 82 },
        { title: "Inception", score: 96 },
        { title: "Tenet", score: 75 },
        { title: "The Prestige", score: 88 },
        { title: "Dunkirk", score: 79 }
    ];

    const k = 3;
    const heap = [];

    const startButton = container.querySelector("[data-start]");
    const resetButton = container.querySelector("[data-reset]");
    const list = container.querySelector("[data-items]");
    const status = container.querySelector("[data-status]");

    if (!startButton || !resetButton || !list || !status) return;

    function siftUp(index) {
        while (index > 0) {
            const parent = Math.floor((index - 1) / 2);

            if (heap[parent].score <= heap[index].score) break;

            [heap[parent], heap[index]] = [heap[index], heap[parent]];
            index = parent;
        }
    }

    function siftDown(index) {
        while (true) {
            const left = index * 2 + 1;
            const right = index * 2 + 2;
            let smallest = index;

            if (left < heap.length && heap[left].score < heap[smallest].score) {
                smallest = left;
            }

            if (right < heap.length && heap[right].score < heap[smallest].score) {
                smallest = right;
            }

            if (smallest === index) break;

            [heap[index], heap[smallest]] = [heap[smallest], heap[index]];
            index = smallest;
        }
    }

    function insert(movie) {
        heap.push(movie);
        siftUp(heap.length - 1);
    }

    function removeMinimum() {
        const minimum = heap[0];
        const last = heap.pop();

        if (heap.length > 0) {
            heap[0] = last;
            siftDown(0);
        }

        return minimum;
    }

    function render() {
        list.replaceChildren();

        heap.forEach((movie, index) => {
            const item = createElement("div", "visual-item");
            const label = createElement("span", "", movie.title);
            const score = createElement("strong", "", movie.score.toString());

            item.append(label, score);

            if (index === 0) item.classList.add("current");

            list.appendChild(item);
        });
    }

    startButton.addEventListener("click", () => {
        heap.length = 0;

        movies.forEach(movie => {
            if (heap.length < k) {
                insert(movie);
            } else if (movie.score > heap[0].score) {
                removeMinimum();
                insert(movie);
            }
        });

        render();

        const results = [...heap].sort((a, b) => b.score - a.score);
        status.textContent = `Top ${k} movies: ${results.map(movie => `${movie.title} (${movie.score})`).join(", ")}.`;
    });

    resetButton.addEventListener("click", () => {
        heap.length = 0;
        render();
        status.textContent = "Heap cleared. Start the demonstration to select the top movies.";
    });

    render();
}
