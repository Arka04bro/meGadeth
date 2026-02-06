// Archaeological Field Assistant - Minimal vanilla JS

document.addEventListener("DOMContentLoaded", function () {
    // --- Mobile nav toggle ---
    var toggle = document.getElementById("navToggle");
    var links = document.getElementById("navLinks");
    if (toggle && links) {
        toggle.addEventListener("click", function () {
            links.classList.toggle("open");
        });
    }

    // --- Upload zone: drag-and-drop + click + preview ---
    document.querySelectorAll(".upload-zone").forEach(function (zone) {
        var input = zone.querySelector('input[type="file"]');
        var preview = zone.querySelector(".upload-preview");

        if (!input) return;

        zone.addEventListener("click", function (e) {
            if (e.target !== input) input.click();
        });

        zone.addEventListener("dragover", function (e) {
            e.preventDefault();
            zone.classList.add("dragover");
        });

        zone.addEventListener("dragleave", function () {
            zone.classList.remove("dragover");
        });

        zone.addEventListener("drop", function (e) {
            e.preventDefault();
            zone.classList.remove("dragover");
            if (e.dataTransfer.files.length) {
                input.files = e.dataTransfer.files;
                showPreview(input, preview);
            }
        });

        input.addEventListener("change", function () {
            showPreview(input, preview);
        });
    });

    function showPreview(input, preview) {
        if (!preview || !input.files || !input.files[0]) return;
        var reader = new FileReader();
        reader.onload = function (e) {
            preview.src = e.target.result;
            preview.classList.add("visible");
        };
        reader.readAsDataURL(input.files[0]);
    }

    // --- Methodology accordion ---
    document.querySelectorAll(".accordion-header").forEach(function (header) {
        header.addEventListener("click", function () {
            var item = header.closest(".accordion-item");
            item.classList.toggle("open");
        });
    });

    // --- Methodology search filter ---
    var searchInput = document.getElementById("methodologySearch");
    if (searchInput) {
        searchInput.addEventListener("input", function () {
            var query = searchInput.value.toLowerCase().trim();
            document.querySelectorAll(".accordion-item").forEach(function (item) {
                var text = item.textContent.toLowerCase();
                item.style.display = query === "" || text.includes(query) ? "" : "none";
            });
        });
    }

    // --- Catalog search filter ---
    var catalogSearch = document.getElementById("catalogSearch");
    if (catalogSearch) {
        catalogSearch.addEventListener("input", function () {
            var query = catalogSearch.value.toLowerCase().trim();
            document.querySelectorAll(".artifact-card").forEach(function (card) {
                var text = card.textContent.toLowerCase();
                card.style.display = query === "" || text.includes(query) ? "" : "none";
            });
        });
    }
});
