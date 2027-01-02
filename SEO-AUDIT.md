# SEO Audit — reads.vianjali.in (31 Dec 2026)
Score: 86/100 technical (new domain DA1, indexing pending — authority is main gap, not on-page)
## Good
HTTPS live 200, mobile viewport, canonical+OG+Twitter all pages, 1 H1/page, BlogPosting+FAQ+Breadcrumb schema posts, author/publisher schema, robots+sitemaps, news-sitemap/feed Success in GSC, uniform 1200x675 covers, alt text, lazy in-post/card images, fetchpriority hero, lightweight HTML 25-35KB posts, no broken internal links, original long articles, AdSense policies pages/footer/cookie notice, Discover: large image+max-image-preview.
## Fixed in this audit (build.py, rebuild zip)
- Title tags 101-110 chars -> 32-59 (keyword clause + brand); H1 unchanged
- Meta descriptions 158-184 -> <=152
- OG image width/height/alt, theme-color, robots max-video-preview
- Byline image empty alt -> descriptive
- Auto Related Stories interlink (3/post) + contact link; no orphan posts
- Sitemap now includes image:image entries per post
- 404 noindex; feed stale "Stories coming soon" removed
- Covers >180KB compressed (213-250KB -> ~150-190KB), progressive JPEG
## Remaining / cannot fix locally
- sitemap.xml "Couldn't fetch" in GSC despite live valid file (Google lag; news/feed Success) — recheck/resubmit
- No pages indexed yet; DA1 new domain — backlinks+daily articles are remedy
- GitHub Pages: no custom cache/security headers, no HTTP/2 push control; Cloudflare proxy could add caching (DNS change decision)
- AdSense: no publisher ID/ads.txt yet (by decision, wait), EEA consent when applying
- Discover/News inclusion not guaranteed; Publisher Center done
- Category pages absent (6 posts; add when 15+ posts), search box absent
- Same fireworks image reused Delhi/Pune/Mumbai in-post — replace with unique photos later
