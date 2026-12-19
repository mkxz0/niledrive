// Public liveness probe for the independent NileMonitor API deployment.
// This checks the function runtime, not external data providers.
export default function handler(req, res) {
  const origin = req.headers.origin;
  if (origin === 'https://mkxz0.github.io') {
    res.setHeader('Access-Control-Allow-Origin', origin);
    res.setHeader('Vary', 'Origin');
  }
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.setHeader('Allow', 'GET, HEAD');
    return res.status(405).json({ error: 'Method not allowed' });
  }
  if (req.method === 'HEAD') return res.status(200).end();
  return res.status(200).json({ service: 'NileMonitor', status: 'ok' });
}
