
// Function to get a random quote
async function getQuote() {

    const quoteElement = document.getElementById("quote");
    const authorElement = document.getElementById("author");
    const errorElement = document.getElementById("error");

    errorElement.innerText = "Loading...";
    quoteElement.innerText = "";
    authorElement.innerText = "";

    try {
        const response = await fetch("/get_quote");

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        quoteElement.innerText = '"' + data.quote + '"';
        authorElement.innerText = "- " + data.author;

        errorElement.innerText = "";

        loadHistory();

    } catch (error) {
        errorElement.innerText =
            "Unable to fetch quote. Please try again!";
    }
}


// Function to load quote history
async function loadHistory() {

    const historyElement = document.getElementById("history");

    try {
        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("History loading failed");
        }

        const data = await response.json();

        historyElement.innerHTML = "";

        data.forEach(item => {

            const row = document.createElement("tr");

            const quoteCell = document.createElement("td");
            quoteCell.innerText = item[0];

            const authorCell = document.createElement("td");
            authorCell.innerText = item[1];

            row.appendChild(quoteCell);
            row.appendChild(authorCell);

            historyElement.appendChild(row);

        });

    } catch (error) {
        historyElement.innerHTML =
            "<tr><td colspan='2'>Unable to load history</td></tr>";
    }
}


// Load history when page opens
window.onload = function() {
    loadHistory();
};
