async function analyzeRepo() {
    const repo = document.getElementById("repoInput").value;
    const output = document.getElementById("output");
    const loading = document.getElementById("loading");

    loading.style.display = "block";
    output.innerText = "";

    const response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ repo: repo })
    });

    const data = await response.json();

    loading.style.display = "none";
    output.innerText = data.final_report;
}