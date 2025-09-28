async function updateCPU() {
    const response = await fetch("/api/cpu");
    const data = await response.json();
    document.getElementById("cpu-total").textContent = data.total;
    
    const coresList = document.getElementById("cpu-cores");
    coresList.innerHTML = "";
    data.per_core.forEach((val, idx) => {
        const li = document.createElement("li");
        li.textContent = `Cœur ${idx}: ${val}%`;
        coresList.appendChild(li);
    });
}

async function updateMemory() {
    const response = await fetch("/api/memory");
    const data = await response.json();
    document.getElementById("mem-percent").textContent = data.percent;
    document.getElementById("mem-used").textContent = data.used;
    document.getElementById("mem-total").textContent = data.total;
}

async function updateDisk() {
    const response = await fetch("/api/disk");
    const data = await response.json();
    document.getElementById("disk-percent").textContent = data.percent;
    document.getElementById("disk-used").textContent = data.used;
    document.getElementById("disk-total").textContent = data.total;
}

async function updateProcesses() {
    const response = await fetch("/api/processes");
    const data = await response.json();

    const table = document.getElementById("process-table");
    table.innerHTML = "";
    data.forEach(proc => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${proc.pid}</td>
            <td>${proc.name}</td>
            <td>${proc.user}</td>
            <td>${proc.cpu}</td>
            <td>${proc.memory}</td>
            <td>${proc.uptime}</td>
        `;
        table.appendChild(row);
    });
}

async function updateServices() {
    const response = await fetch("/api/services");
    const data = await response.json();

    const table = document.getElementById("services-table");
    table.innerHTML = "";
    Object.entries(data).forEach(([service, status]) => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${service}</td>
            <td style="color:${status ? 'green' : 'red'}">
                ${status ? 'Actif' : 'Inactif'}
            </td>
        `;
        table.appendChild(row);
    });
}

async function updatePorts() {
    const response = await fetch("/api/ports");
    const data = await response.json();

    const table = document.getElementById("ports-table");
    table.innerHTML = "";
    Object.entries(data).forEach(([port, status]) => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${port}</td>
            <td style="color:${status ? 'green' : 'red'}">
                ${status ? 'Ouvert' : 'Fermé'}
            </td>
        `;
        table.appendChild(row);
    });
}


function refreshAll() {
    updateCPU();
    updateMemory();
    updateDisk();
    updateProcesses();
    updateServices();
    updatePorts();
}

// Rafraîchissement toutes les 2 secondes
setInterval(refreshAll, 2000);
refreshAll();

