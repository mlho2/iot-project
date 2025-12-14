const canvas = document.getElementById("radar");
const ctx = canvas.getContext("2d");
const width = canvas.width;
const height = canvas.height;
const centerX = width / 2;
const centerY = height / 2;
let sweepAngle = 0;

let beacons = [];
let pis = [];

async function fetchData() {
    try {
        const [beaconsRes, pisRes] = await Promise.all([
            fetch("/api/beacons"),
            fetch("/api/pis")
        ]);
        beacons = await beaconsRes.json();
        pis = await pisRes.json();
    } catch(e) {
        console.error("Failed to fetch data:", e);
    }
}

// Compute dynamic scale
function computeScale() {
    let maxDistance = 1; // avoid division by zero
    const items = [...beacons, ...pis];
    for (let item of items) {
        const distance = Math.sqrt(item.x**2 + item.y**2);
        if (distance > maxDistance) maxDistance = distance;
    }
    // Leave 10% margin
    return (Math.min(width, height) / 2 - 20) / (maxDistance * 1.1);
}

function drawRadar() {
    ctx.clearRect(0, 0, width, height);

    const scale = computeScale();

    // Radar circles
    ctx.strokeStyle = "#0f0";
    ctx.lineWidth = 1;
    for(let r = 50; r <= Math.min(width, height)/2; r += 50){
        ctx.beginPath();
        ctx.arc(centerX, centerY, r, 0, 2*Math.PI);
        ctx.stroke();
    }

    // Sweep line
    ctx.strokeStyle = "rgba(0,255,0,0.3)";
    const rad = (sweepAngle * Math.PI) / 180;
    const maxRadius = Math.min(width, height)/2;
    ctx.beginPath();
    ctx.moveTo(centerX, centerY);
    ctx.lineTo(centerX + maxRadius * Math.cos(rad), centerY + maxRadius * Math.sin(rad));
    ctx.stroke();
    sweepAngle = (sweepAngle + 2) % 360;

    // Draw Pis
    ctx.fillStyle = "#0ff";
    ctx.font = "12px monospace";
    for(let pi of pis){
        let x = centerX + pi.x * scale;
        let y = centerY + pi.y * scale;

        x = Math.max(0, Math.min(width, x));
        y = Math.max(0, Math.min(height, y));

        ctx.beginPath();
        ctx.arc(x, y, 8, 0, 2*Math.PI);
        ctx.fill();
        ctx.fillText(pi.name, x + 5, y - 5);
    }

    // Draw Beacons
    ctx.fillStyle = "#ff0";
    for(let b of beacons){
        let x = centerX + b.x * scale;
        let y = centerY + b.y * scale;

        x = Math.max(0, Math.min(width, x));
        y = Math.max(0, Math.min(height, y));

        ctx.beginPath();
        ctx.arc(x, y, 6, 0, 2*Math.PI);
        ctx.fill();
        ctx.fillText(b.name, x + 5, y - 5);
    }
}

async function updateLoop(){
    await fetchData();
    drawRadar();
    requestAnimationFrame(updateLoop);
}

updateLoop();
