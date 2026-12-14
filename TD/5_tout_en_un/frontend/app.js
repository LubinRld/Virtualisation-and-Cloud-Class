const API_URL = window.API_URL || "http://localhost:5000";

function update(route) {
  const statusEl = document.getElementById("status");
  const valueEl = document.getElementById("value");

  statusEl.textContent = "Chargement…";

  fetch(API_URL + route)
    .then((response) => {
      if (!response.ok) {
        throw new Error("HTTP error " + response.status);
      }
      return response.text();
    })
    .then((data) => {
      valueEl.textContent = data;
      statusEl.textContent = "OK";
    })
    .catch((error) => {
      console.error(error);
      statusEl.textContent = "Erreur : " + error.message;
    });
}

update("/cpt");