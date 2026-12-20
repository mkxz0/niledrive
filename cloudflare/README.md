# NileMonitor Cloudflare Worker

This folder contains the server-side AI proxy for the personal GitHub Pages build.

## Deploy to the existing Worker

1. Open Cloudflare Dashboard → Workers & Pages → `nilemonitor-api`.
2. Open the Worker editor and replace the Hello World source with the complete contents of [worker.js](./worker.js).
3. Save and deploy.
4. In Settings → Variables and Secrets, add a **Secret**:
   - Name: `GROQ_API_KEY`
   - Value: a newly generated Groq API key. Do not commit it or paste it into GitHub source.
5. Optionally add a plain-text variable `GROQ_MODEL` with value `openai/gpt-oss-120b`.
6. Test `https://nilemonitor-api.fddfgr9.workers.dev/health`; it should return JSON with `status: "ok"`.

In the Worker settings, also create a Rate Limiting binding named `CHAT_RATE_LIMITER` and set a conservative limit for chat requests (for example, 10 requests per 10 minutes per IP). The code enforces this binding when present; without it, there is no server-side request quota.\n\nThe worker defaults to Groq's production model `openai/gpt-oss-120b`. The previous `llama-3.3-70b-versatile` model has been retired for Groq's self-serve plans. See the [official Groq model list](https://console.groq.com/docs/models) and [deprecation notes](https://console.groq.com/docs/deprecations).

## Connect GitHub Pages

In GitHub → Settings → Secrets and variables → Actions → Variables, set:

- `NILEMONITOR_API_URL` = `https://nilemonitor-api.fddfgr9.workers.dev`

The Pages workflow passes this as `VITE_WS_API_URL`. Re-run the **Deploy NileMonitor** workflow after changing it.

## Important security and capability notes

- The Groq key remains in the Worker secret and is never sent to the browser.
- The Worker accepts browser requests from the NileMonitor Pages origin and local Vite development. CORS is a browser policy, **not authentication**; a non-browser client can forge an Origin header.
- Because GitHub Pages is public, the Worker endpoint is also callable by others unless you add Cloudflare rate limiting and/or Cloudflare Access. Set a restrictive rate limit for `POST /api/chat` before using a paid Groq account. For actual private access, protect the site and API with Cloudflare Access or move the site behind an access-controlled host.
- This Worker provides Groq text generation only. It does not reproduce the original WorldMonitor live-feed retrieval, article citations, dashboard data tools, billing, or account features. The assistant is instructed not to pretend it has live data.
- Health checks prove only that the Worker is running; test an actual chat request after adding the secret.
