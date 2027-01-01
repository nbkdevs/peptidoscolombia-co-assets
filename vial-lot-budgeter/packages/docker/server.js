'use strict';
const fs = require('fs'), http = require('http'), path = require('path'), { URL } = require('url'), { calculateBudget } = require('./core');
const PORT = Number(process.env.PORT || 8080);
const HTML = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
http.createServer((req, res) => {
  const u = new URL(req.url, 'http://127.0.0.1:' + PORT);
  if (u.pathname === '/api/health') { res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ status: 'ok' })); }
  if (u.pathname === '/api/budget') {
    try {
      const data = calculateBudget({ vials: parseInt(u.searchParams.get('vials') || '10', 10), unitPrice: Number(u.searchParams.get('unitPrice') || '433560'), mgPerVial: Number(u.searchParams.get('mgPerVial') || '10'), aliquots: parseInt(u.searchParams.get('aliquots') || '10', 10) });
      res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify(data));
    } catch (err) { res.writeHead(400, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ error: err.message })); }
  }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(HTML);
}).listen(PORT, '0.0.0.0', () => console.log('vial-lot-budgeter listening on ' + PORT));
