/* Deployed Cloudflare Worker for https://cdn.oceanforge.org/ (service: rainbowyuyu-cdn).
 * Multi-origin edge cache proxy with 1-year immutable caching for versioned assets
 * and stale-while-revalidate for daily GitHub Actions metrics.
 */
const ALLOWED_PREFIXES = [
  "/assets/",
  "/github-metrics/",
  "/profile-3d-contrib/",
  "/profile-snake-contrib/",
];
const ALLOWED_EXACT = new Set([
  "/", "/index.html", "/styles.css", "/script.js", "/sw.js", "/THIRD_PARTY_NOTICES.md",
]);

const MIME_MAP = {
  ".svg": "image/svg+xml; charset=utf-8",
  ".webp": "image/webp",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".mp4": "video/mp4",
  ".json": "application/json; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".html": "text/html; charset=utf-8",
  ".md": "text/markdown; charset=utf-8",
};

function guessMime(pathname, fallback) {
  const low = pathname.toLowerCase();
  for (const [ext, mime] of Object.entries(MIME_MAP)) {
    if (low.endsWith(ext)) return mime;
  }
  return fallback || "application/octet-stream";
}

function getCacheControl(pathname, hasVersion) {
  if (pathname.startsWith("/assets/") && hasVersion) {
    return "public, max-age=31536000, s-maxage=31536000, immutable";
  }
  if (pathname.startsWith("/assets/")) {
    return "public, max-age=86400, s-maxage=604800, stale-while-revalidate=604800";
  }
  if (
    pathname.startsWith("/github-metrics/") ||
    pathname.startsWith("/profile-3d-contrib/") ||
    pathname.startsWith("/profile-snake-contrib/")
  ) {
    return "public, max-age=1800, s-maxage=3600, stale-while-revalidate=86400";
  }
  return "public, max-age=300, s-maxage=600, stale-while-revalidate=86400";
}

async function fetchWithTimeout(url, timeoutMs) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    return await fetch(url, {
      signal: ctrl.signal,
      cf: { cacheEverything: true, cacheTtl: 3600 },
      headers: { "User-Agent": "rainbowyuyu-cdn/1.0" },
    });
  } finally {
    clearTimeout(timer);
  }
}

export default {
  async fetch(request, env, ctx) {
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Method Not Allowed", { status: 405 });
    }
    const url = new URL(request.url);
    const pathname = url.pathname;

    if (pathname === "/health") {
      return new Response(JSON.stringify({ ok: true, service: "rainbowyuyu-cdn", ts: new Date().toISOString() }), {
        headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
      });
    }

    const allowed = ALLOWED_EXACT.has(pathname) || ALLOWED_PREFIXES.some(p => pathname.startsWith(p));
    if (!allowed || pathname.includes("..")) {
      return new Response("Not Found", { status: 404 });
    }

    const targetPath = pathname === "/" ? "/index.html" : pathname;
    const version = url.searchParams.get("v") || "";
    const cacheKeyUrl = new URL(url.origin + targetPath + (version ? "?v=" + encodeURIComponent(version) : ""));
    const cacheKey = new Request(cacheKeyUrl.toString(), { method: "GET" });
    const cache = caches.default;

    const cached = await cache.match(cacheKey);
    if (cached) {
      const hitHeaders = new Headers(cached.headers);
      hitHeaders.set("X-Rainbow-Cache", "HIT");
      return new Response(request.method === "HEAD" ? null : cached.body, {
        status: cached.status,
        headers: hitHeaders,
      });
    }

    const qSuffix = version ? "?v=" + encodeURIComponent(version) : "";
    const origins = [
      { name: "gh-pages", url: "https://rainbowyuyu.github.io/rainbowyuyu" + targetPath + qSuffix, timeout: 6000 },
      { name: "jsdelivr", url: "https://cdn.jsdelivr.net/gh/rainbowyuyu/rainbowyuyu@main" + targetPath, timeout: 6000 },
      { name: "gh-raw", url: "https://raw.githubusercontent.com/rainbowyuyu/rainbowyuyu/main" + targetPath + qSuffix, timeout: 5000 },
    ];

    let upstream = null;
    let chosenOrigin = "";
    for (const orig of origins) {
      try {
        const res = await fetchWithTimeout(orig.url, orig.timeout);
        if (res.ok) {
          upstream = res;
          chosenOrigin = orig.name;
          break;
        }
      } catch (_) {}
    }

    if (!upstream) {
      return new Response("Upstream temporarily unavailable", {
        status: 502,
        headers: { "Cache-Control": "no-store", "X-Rainbow-Cache": "MISS-ERROR" },
      });
    }

    const headers = new Headers();
    headers.set("Content-Type", guessMime(targetPath, upstream.headers.get("Content-Type")));
    headers.set("Cache-Control", getCacheControl(targetPath, Boolean(version)));
    headers.set("Access-Control-Allow-Origin", "*");
    headers.set("X-Rainbow-Origin", chosenOrigin);
    headers.set("X-Rainbow-Cache", "MISS");
    const etag = upstream.headers.get("ETag");
    if (etag) headers.set("ETag", etag);

    const bodyBuf = await upstream.arrayBuffer();
    headers.set("Content-Length", String(bodyBuf.byteLength));

    const respToCache = new Response(bodyBuf, { status: 200, headers });
    ctx.waitUntil(cache.put(cacheKey, respToCache.clone()));

    return new Response(request.method === "HEAD" ? null : bodyBuf, {
      status: 200,
      headers,
    });
  },
};
