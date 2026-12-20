/**
 * Resolve a root-relative static file (`/data/...`, `/textures/...`) against the
 * origin that served this bundle.
 *
 * The MCP Apps views run inside a host sandbox on another origin. Claude's
 * sandbox blocks `<base>`, so a bare `/data/countries.geojson` resolves against
 * the sandbox and 404s. `import.meta.url` is the bundle's own URL on the
 * WorldMonitor origin. When page and bundle share an origin (the web app, the
 * desktop app, dev), or the bundle was not loaded over HTTP (tests), the path
 * is returned unchanged.
 */
export function resolveStaticAssetUrl(path: string, bundleUrl: string, pageOrigin: string | undefined): string {
  if (pageOrigin === undefined) return path;
  const url = new URL(path, bundleUrl);
  if (url.protocol !== 'https:' && url.protocol !== 'http:') return path;
  return url.origin === pageOrigin ? path : url.href;
}

/** Prefix root-relative assets with Vite's deployment base when needed. */
export function withBasePath(path: string, base: string): string {
  if (!path.startsWith('/') || !base || base === '/') return path;
  return `${base.replace(/\/+$/, '')}${path}`;
}

export function staticAssetUrl(path: string): string {
  // GitHub Pages project sites are hosted below a repository path (for
  // example /niledrive/), unlike custom-domain deployments at /. Root-relative
  // paths must include Vite's configured base or textures/data are requested
  // from the host root and return 404.
  const assetPath = withBasePath(path, import.meta.env.BASE_URL || '/');
  return resolveStaticAssetUrl(assetPath, import.meta.url, typeof location === 'undefined' ? undefined : location.origin);
}
