// /api/state — shared task state via Redis (Vercel marketplace)
// GET → returns { tasks, updatedAt, updatedBy }
// POST { tasks, updatedBy } → saves and returns wrapped object

const { createClient } = require('redis');

const KEY = 'bootcamp:tasks:v1';

let _client;
async function getClient() {
  if (_client && _client.isOpen) return _client;
  _client = createClient({ url: process.env.REDIS_URL });
  _client.on('error', (err) => console.error('Redis error:', err));
  await _client.connect();
  return _client;
}

module.exports = async function handler(req, res) {
  // CORS — allow our own origin and any preview deployments
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }

  try {
    const client = await getClient();

    if (req.method === 'GET') {
      const raw = await client.get(KEY);
      if (!raw) {
        return res.status(200).json({
          tasks: {},
          updatedAt: null,
          updatedBy: null,
          version: 0,
        });
      }
      const parsed = JSON.parse(raw);
      return res.status(200).json(parsed);
    }

    if (req.method === 'POST') {
      const body = req.body || {};
      if (typeof body !== 'object' || body === null) {
        return res.status(400).json({ error: 'Body must be an object' });
      }
      const tasks = body.tasks && typeof body.tasks === 'object' ? body.tasks : {};
      const updatedBy = (body.updatedBy || 'anonymous').toString().slice(0, 100);

      // Read current to bump version
      let current = { version: 0 };
      const raw = await client.get(KEY);
      if (raw) {
        try { current = JSON.parse(raw); } catch (e) { current = { version: 0 }; }
      }

      const wrapped = {
        tasks,
        updatedAt: new Date().toISOString(),
        updatedBy,
        version: (current.version || 0) + 1,
      };
      await client.set(KEY, JSON.stringify(wrapped));
      return res.status(200).json(wrapped);
    }

    return res.status(405).json({ error: 'Method not allowed' });
  } catch (e) {
    console.error('Handler error:', e);
    return res.status(500).json({ error: e.message || 'Internal error' });
  }
};
