# NileMonitor independent deployment

## Frontend

GitHub Pages builds the local source in `.github/workflows/pages.yml`. Configure these repository Actions variables before running the Pages workflow:

- `NILEMONITOR_API_URL`: HTTPS origin of the deployed NileMonitor API (no trailing path).
- `NILEMONITOR_CLERK_PUBLISHABLE_KEY`: public Clerk publishable key for the NileMonitor Clerk application.
- `NILEMONITOR_CONVEX_URL`: public URL of the NileMonitor Convex deployment.

The Clerk application must allow the deployed browser origin `https://mkxz0.github.io` and the `/niledrive/` application path in its allowed origins/redirect configuration. A missing Clerk key disables browser authentication; a missing Convex URL disables account-backed entitlements and sync.

The current Cloudflare Worker example that returns `NileMonitor API is running!` is only a liveness/demo response. It does not implement the application's `/api/*` routes and MUST NOT be used as `NILEMONITOR_API_URL`.

## Backend

GitHub Pages cannot run server functions. Deploy the repository's API and server code on a compatible serverless platform, using the included `vercel.json` as a starting point. Review the upstream deployment configuration, environment variables and external service requirements before deploying. The API must allow the exact browser origin `https://mkxz0.github.io`; CORS entries have been added in `api/_cors.js` and `server/cors.ts`. If using another gateway or worker, configure its CORS policy too.

Provision your own credentials and storage for the services you enable. Never put secrets in `VITE_` variables or commit them to the repository. Clerk requires its own application configuration; Convex requires a deployed project and its auth provider configuration. Paid Pro checkout and entitlements additionally require your own payment-provider configuration and server-side secrets. The API origin variable alone does not provision these services. Verify each enabled endpoint and disable unavailable panels before production use.

## Attribution

The project is derived from World Monitor. Preserve the AGPL-3.0 license, copyright notices and applicable source availability obligations. Branding changes do not remove upstream attribution requirements.

## Status

The Pages frontend can be built independently, but independent API, authentication, database and payment infrastructure must be provisioned and tested before the site can be considered production-ready. No upstream API availability or production readiness is guaranteed.
