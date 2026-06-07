const express = require('express');
const app = express();
const PORT = 4000; // Ini port utama untuk mengakses Load Balancer

// Daftar 3 server target yang tadi sudah Anda aktifkan
const servers = [
    'http://localhost:3001',
    'http://localhost:3002',
    'http://localhost:3003'
];

let currentIndex = 0;

app.use(async (req, res) => {
    // Algoritma Round Robin: Memilih server secara bergiliran (0 -> 1 -> 2 -> kembali ke 0)
    const targetServer = servers[currentIndex];
    currentIndex = (currentIndex + 1) % servers.length;

    console.log(`🔄 Mengarahkan request ke target: ${targetServer}`);

    try {
        // Mengirimkan request ke server target yang terpilih
        const response = await fetch(targetServer);
        const body = await response.text();
        res.send(`[Melalui Load Balancer Port ${PORT}] -> ${body}`);
    } catch (error) {
        res.status(500).send(`Server tujuan (${targetServer}) sedang offline.`);
    }
});

app.listen(PORT, () => {
    console.log(`🚀 LOAD BALANCER (Round Robin) aktif di http://localhost:${PORT}`);
});