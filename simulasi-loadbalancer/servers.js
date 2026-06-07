const express = require('express');

function createServer(port, serverName) {
    const app = express();

    app.get('/', (req, res) => {
        // Penundaan acak biar kelihatan proses load balancing-nya
        const delay = Math.random() * 2000; 
        setTimeout(() => {
            console.log(`[${serverName}] Menerima request di port ${port}`);
            res.send(`Respons dari ${serverName} (Port ${port})`);
        }, delay);
    });

    app.listen(port, () => {
        console.log(`✅ ${serverName} sudah aktif di http://localhost:${port}`);
    });
}

// Menjalankan 3 server tiruan sekaligus
createServer(3001, 'Server-Amsal-1');
createServer(3002, 'Server-Amsal-2');
createServer(3003, 'Server-Amsal-3');