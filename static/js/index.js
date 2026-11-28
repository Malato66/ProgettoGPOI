document.addEventListener("DOMContentLoaded", function () {
    const canvasElement = document.getElementById("mappaGlobale");
    const datiElement = document.getElementById("dati-punti");

    // Eseguiamo il codice solo se nella pagina è presente il grafico
    if (!canvasElement || !datiElement) return;

    const puntiDatabase = JSON.parse(datiElement.textContent);
    const ctx = canvasElement.getContext("2d");

    // Leggiamo i partiti passati tramite {{ partiti_json|json_script:"dati-partiti" }}
    const partitiElement = document.getElementById("dati-partiti");
    const listaPartiti = partitiElement ? JSON.parse(partitiElement.textContent) : [];
    const baseStaticUrl = typeof STATIC_URL !== "undefined" ? STATIC_URL : "/static/";

    // Prepariamo i punti e le immagini dei loghi per Chart.js
    const datiPartiti = listaPartiti.map(p => ({ x: p.x, y: p.y, nome: p.nome }));
    const iconePartiti = listaPartiti.map(p => {
        const img = new Image();
        img.src = baseStaticUrl + p.logo;
        img.width = 28;
        img.height = 28;
        return img;
    });

    // Plugin per colorare i 4 quadranti sullo sfondo
    const quadrantiPlugin = {
        id: "quadrantiColorati",
        beforeDraw(chart) {
            const { ctx, chartArea: { left, top, right, bottom }, scales: { x, y } } = chart;
            const midX = x.getPixelForValue(0);
            const midY = y.getPixelForValue(0);

            ctx.save();
            // Alto-Sinistra (Autoritario - Sinistra)
            ctx.fillStyle = "rgba(255, 99, 132, 0.15)";
            ctx.fillRect(left, top, midX - left, midY - top);

            // Alto-Destra (Autoritario - Destra)
            ctx.fillStyle = "rgba(54, 162, 235, 0.15)";
            ctx.fillRect(midX, top, right - midX, midY - top);

            // Basso-Sinistra (Libertario - Sinistra)
            ctx.fillStyle = "rgba(75, 192, 192, 0.15)";
            ctx.fillRect(left, midY, midX - left, bottom - midY);

            // Basso-Destra (Libertario - Destra)
            ctx.fillStyle = "rgba(255, 206, 86, 0.15)";
            ctx.fillRect(midX, midY, right - midX, bottom - midY);
            ctx.restore();
        }
    };

    new Chart(ctx, {
        type: "scatter",
        data: {
            datasets: [
                {
                    label: "Risultati Anonimi",
                    data: puntiDatabase,
                    backgroundColor: "rgba(217, 4, 41, 0.75)",
                    borderColor: "#ffffff",
                    borderWidth: 1.5,
                    pointRadius: 7,
                    pointHoverRadius: 9,
                    order: 2 // Disegnato sotto alle icone dei partiti
                },
                {
                    label: "Partiti di Riferimento",
                    data: datiPartiti,
                    pointStyle: iconePartiti, // Usa i loghi come marker
                    pointRadius: 14,
                    pointHoverRadius: 18,
                    order: 1 // Disegnato in primo piano
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: {
                    min: -25,
                    max: 25,
                    title: {
                        display: true,
                        text: "← Sinistra Economica   |   Destra Economica →",
                        font: { weight: "bold" }
                    },
                    grid: {
                        color: (c) => (c.tick.value === 0 ? "#000000" : "#e0e0e0"),
                        lineWidth: (c) => (c.tick.value === 0 ? 2 : 1)
                    }
                },
                y: {
                    min: -12,
                    max: 12,
                    title: {
                        display: true,
                        text: "← Libertario   |   Autoritario →",
                        font: { weight: "bold" }
                    },
                    grid: {
                        color: (c) => (c.tick.value === 0 ? "#000000" : "#e0e0e0"),
                        lineWidth: (c) => (c.tick.value === 0 ? 2 : 1)
                    }
                }
            },
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function (context) {
                            const punto = context.raw;
                            if (punto.nome) {
                                return `${punto.nome} (X: ${punto.x}, Y: ${punto.y})`;
                            }
                            return `Coordinate: (X: ${punto.x}, Y: ${punto.y})`;
                        }
                    }
                }
            }
        },
        plugins: [quadrantiPlugin]
    });
});
