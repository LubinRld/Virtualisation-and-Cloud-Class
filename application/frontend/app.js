const API_URL = window.API_URL || "http://localhost:8000";
const REFRESH_INTERVAL_MS = 2000;

let allMeasurements = [];

const tbody = document.getElementById("measurements-body");
const totalCount = document.getElementById("total-count");
const anomalyCount = document.getElementById("anomaly-count");
const typeFilter = document.getElementById("type-filter");
const anomalyOnly = document.getElementById("anomaly-only");
const refreshBtn = document.getElementById("refresh-btn");
const errorMsg = document.getElementById("error-msg");

function formatTimestamp(ts) {
  const date = new Date(ts);
  return Number.isNaN(date.getTime()) ? ts : date.toLocaleString();
}

function render() {
  const selectedType = typeFilter.value;
  const onlyAnomalies = anomalyOnly.checked;

  const filtered = allMeasurements.filter((m) => {
    const matchType = selectedType === "all" || m.type === selectedType;
    const matchAnomaly = !onlyAnomalies || m.is_anomaly === true;
    return matchType && matchAnomaly;
  });

  totalCount.textContent = allMeasurements.length;
  anomalyCount.textContent = allMeasurements.filter((m) => m.is_anomaly).length;

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="5" class="empty">No measurements found.</td></tr>`;
    return;
  }

  tbody.innerHTML = filtered
    .map((m) => {
      const badgeClass = m.is_anomaly ? "badge-anomaly" : "badge-ok";
      const badgeText = m.is_anomaly ? "ANOMALY" : "OK";

      return `
        <tr>
          <td>${formatTimestamp(m.timestamp)}</td>
          <td>${m.sensor_id}</td>
          <td>${m.type}</td>
          <td>${m.value} ${m.unit}</td>
          <td><span class="badge ${badgeClass}">${badgeText}</span></td>
        </tr>
      `;
    })
    .join("");
}

async function fetchMeasurements() {
  try {
    const response = await fetch(`${API_URL}/api/measurements`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    allMeasurements = await response.json();
    errorMsg.hidden = true;
    render();
  } catch (error) {
    errorMsg.textContent = `Unable to reach API at ${API_URL}: ${error.message}`;
    errorMsg.hidden = false;
  }
}

typeFilter.addEventListener("change", render);
anomalyOnly.addEventListener("change", render);
refreshBtn.addEventListener("click", fetchMeasurements);

fetchMeasurements();
setInterval(fetchMeasurements, REFRESH_INTERVAL_MS);
