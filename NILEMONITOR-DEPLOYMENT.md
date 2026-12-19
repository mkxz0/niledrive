# NileMonitor independent deployment

## Frontend
GitHub Pages builds the local source in .github/workflows/pages.yml. Set the repository Actions variable NILEMONITOR_API_URL to the HTTPS origin of your own API deployment (no trailing path), then rerun the Pages workflow. Without it, the Pages site has no API server; live panels may be unavailable.

## Backend
GitHub Pages cannot run server functions. Deploy the repository's API and server code on a compatible serverless platform, using the included vercel.json as a starting point. Review the upstream deployment configuration, environment variables and external service requirements before deploying. The API must allow the exact browser origin https://mkxz0.github.io; CORS entries have been added in api/_cors.js and server/cors.ts. If using another gateway or worker, configure its CORS policy too.

Provision your own credentials and storage for the services you enable. Never put secrets in VITE_ variables or commit them to the repository. Some optional features require separate authentication, database, relay or paid provider setup. The API origin variable alone does not provision these services. Verify each enabled endpoint and disable unavailable panels before production use.

## Attribution
The project is derived from World Monitor. Preserve the AGPL-3.0 license, copyright notices and applicable source availability obligations. Branding changes do not remove upstream attribution requirements.

## Status
Independent infrastructure has not yet been provisioned. No upstream API availability or production readiness is guaranteed.
