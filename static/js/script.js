
// Configure Markdown rendering
if (window.marked) {
    marked.setOptions({
        gfm: true,
        breaks: true
    });
}

// Navigation between pages
function showPage(pageId) {
    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active-page");
    });

    document.getElementById(pageId).classList.add("active-page");

    document.querySelectorAll(".nav-item").forEach(button => {
        button.classList.toggle("active", button.dataset.page === pageId);
    });

    const titles = {
        dashboard: "Dashboard",
        explanation: "Code Explanation",
        bugs: "Bug Detection",
        optimization: "Code Optimization",
        generation: "Code Generation"
    };

    document.getElementById("current-page").textContent = titles[pageId];
}


// Navigation button events
document.querySelectorAll(".nav-item").forEach(button => {
    button.addEventListener("click", () => {
        showPage(button.dataset.page);
    });
});


// Render AI response as formatted Markdown
function displayFormattedResult(resultBox, content) {
    if (window.marked && window.DOMPurify) {
        const html = marked.parse(content);
        resultBox.innerHTML = DOMPurify.sanitize(html);
    } else {
        resultBox.textContent = content;
    }
}


// AI feature execution
async function runAI(feature) {

    const language = document.getElementById(feature + "-language").value;

    let payload = { language };

    if (feature === "generation") {
        payload.requirement = document
            .getElementById("generation-requirement")
            .value.trim();

        if (!payload.requirement) {
            alert("Please describe what code you want to generate.");
            return;
        }

    } else {
        payload.code = document
            .getElementById(feature + "-code")
            .value.trim();

        if (!payload.code) {
            alert("Please enter some code first.");
            return;
        }
    }

    const resultBox = document.getElementById(feature + "-result");

    const button = document.querySelector(
        `button[onclick="runAI('${feature}')"]`
    );

    const endpoints = {
        explanation: "/api/explain",
        bugs: "/api/debug",
        optimization: "/api/optimize",
        generation: "/api/generate"
    };

    const buttonNames = {
        explanation: "✦ Explain Code",
        bugs: "⚡ Detect Bugs",
        optimization: "◉ Optimize Code",
        generation: "✦ Generate Code"
    };

    resultBox.style.display = "block";
    resultBox.innerHTML = `
        <div class="loading-message">
            <span class="loading-spinner"></span>
            AI is analyzing your request. Please wait...
        </div>
    `;

    button.disabled = true;
    button.textContent = "Processing...";

    try {

        const response = await fetch(endpoints[feature], {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        displayFormattedResult(resultBox, data.result);

    } catch (error) {

        resultBox.textContent = "Error: " + error.message;

    } finally {

        button.disabled = false;
        button.textContent = buttonNames[feature];

    }
}
