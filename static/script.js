
async function loadAPIs() {

    const response = await fetch("/apis");
    const apis = await response.json();

    const list = document.getElementById("api-list");

    list.innerHTML = "";

    let up = 0;
    let down = 0;

    apis.forEach(api => {

        if (api.status === "UP") up++;
        if (api.status === "DOWN") down++;

        list.innerHTML += `
            <tr>
                <td>${api.name}</td>
                <td>${api.url}</td>
                <td class="${api.status}">${api.status}</td>
                <td>${api.response_time || 0} ms</td>
                <td>${api.last_checked || "-"}</td>
                <td>
                    <button onclick="checkAPI(${api.id})">
                        Check
                    </button>
                </td>
            </tr>
        `;
    });

    document.getElementById("total").innerText = apis.length;
    document.getElementById("up").innerText = up;
    document.getElementById("down").innerText = down;
}

async function addAPI() {

    const name = document.getElementById("name").value.trim();
    const url = document.getElementById("url").value.trim();

    if (!name || !url) {
        alert("Please enter API name and URL");
        return;
    }

    try {
        const response = await fetch("/add", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({name, url})
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Unable to add API");
            return;
        }

        document.getElementById("name").value = "";
        document.getElementById("url").value = "";

        alert(result.message);
        loadAPIs();

    } catch (error) {
        alert("Server connection failed");
    }
}

async function checkAPI(id) {

    await fetch(`/check/${id}`, {
        method: "POST"
    });

    loadAPIs();
}

loadAPIs();

setInterval(loadAPIs, 5000);
