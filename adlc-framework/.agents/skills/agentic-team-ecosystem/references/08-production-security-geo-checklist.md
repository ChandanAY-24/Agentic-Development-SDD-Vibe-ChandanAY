# 08 — Production, Security, GEO & Store Publishing Checklists

<!-- SDD-VIBE-3D-DIAGRAM -->
![Defense-in-Depth Security 3D Stack](../../../../docs/diagrams/3d-security-defense.svg)

**Scope:** Concrete, actionable verification checklists for **Team 4 (Dev)**, **Team 6 (Security)**, **Team 8 (QA)**, **Team 9 (Deployment Ops)**, and **Team 13 (Growth & Store)**. Inspired by practical indie-to-production engineering playbooks; all items are **framework-agnostic** and **Developer Choice**.

---

## 1. 27-Point Pre-Launch Security Audit (Team 4 & Team 6)

Run before any public or production release (complementing `docs/security.md` and `/security-audit-ca-agent`):

### Secrets & Repository Hygiene
1. **No hardcoded secrets** in source, tests, or config—all keys loaded via environment/secret store.
2. **`.env` gitignored** and `.env.example` contains placeholder values only.
3. **Git history scanned** (`gitleaks` / `trufflehog`) for accidentally committed keys in prior commits.
4. **Logs PII/secret redacted**—verify `logs/*.log` never record tokens, passwords, cookies, or raw PII.
5. **Client bundle audit**—ensure no server-only or admin API keys are exposed in frontend JS/mobile builds.

### Authentication, Sessions & 2FA Edge Cases
6. **Server-side session/JWT validation**—signature, `exp`, `iss`, `aud` verified on every protected request.
7. **HttpOnly, Secure, SameSite cookies** for browser sessions; short-lived access tokens + rotated refresh tokens.
8. **Admin 2FA/MFA enforced** for all privileged/staff accounts—no role bypasses.
9. **2FA Edge Case #1 (Recovery/Backup Codes):** Backup codes are hashed at rest, single-use, and invalidated upon rotation.
10. **2FA Edge Case #2 (Enrollment & Session Binding):** Enabling/disabling 2FA requires current password + valid OTP and invalidates all other active sessions.
11. **Brute-force & credential-stuffing protection**—rate-limiting + exponential backoff on login, OTP, and password-reset endpoints.
12. **Password reset tokens**—cryptographically random, single-use, short TTL (≤ 15 min), invalidated after use.

### Authorization, Input & File Upload Safety
13. **Server-side RBAC/ABAC & IDOR checks**—every resource read/write verifies ownership or role on the backend.
14. **Parameterized queries / ORM bindings**—zero string-concatenated SQL or NoSQL operator injection.
15. **XSS & CSP protection**—output encoding, sanitized rich text, strict `Content-Security-Policy`.
16. **CSRF protection** on state-changing cookie-authenticated endpoints.
17. **SSRF protection**—allowlist outbound URLs/domains and block private/metadata IP ranges (`169.254.169.254`).
18. **Hidden File Extension & Upload Safety:** Reject deceptive double extensions (e.g., `.jpg.exe`, `.pdf.js`), validate **magic bytes** (not just `Content-Type` or filename), enforce max file size, and store uploads outside executable web roots with randomized names.

### API, Payments, Bot Defense & Recovery
19. **Strict CORS allowlist**—never reflect arbitrary `Origin` headers with `Access-Control-Allow-Credentials: true`.
20. **Rate limiting & bot defense** on public endpoints, forms, and AI/LLM inference routes (preventing wallet-draining).
21. **Payment webhook verification**—verify cryptographic webhook signatures (Stripe/Razorpay/etc.) and enforce **idempotency keys** so duplicate events never double-credit.
22. **Server-side price & entitlement calculation**—never trust client-submitted totals, discounts, or tier flags.
23. **Security headers enabled** (`HSTS`, `X-Content-Type-Options: nosniff`, `X-Frame-Options` / `frame-ancestors`).
24. **Dependency & container CVE scan** (`npm audit` / `pip-audit` / `trivy`) with zero unresolved `CRITICAL`/`HIGH` findings.
25. **Error responses sanitized**—no stack traces, SQL errors, or internal paths returned to clients.
26. **Automated encrypted DB backups** tested with a documented restore drill (`docs/runbook.md`).
27. **Admin/internal routes isolated**—protected by auth + IP/VPN/2FA, never discoverable via unauthenticated enumeration.

---

## 2. Pre-Launch Production & Free-Tier Stack Matrix (Team 9)

When launching MVPs or indie/SaaS apps with minimal burn, evaluate free/low-cost tiers against `docs/tech-stacks.md` constraints:

| Layer | Free / Indie-Friendly Tier Pattern | Production Gate Before Scaling |
|---|---|---|
| **Web / Frontend Hosting** | Edge static + SSR platforms (e.g., Vercel, Cloudflare Pages, Netlify) | Custom domain, HTTPS, preview environments, cache headers |
| **Backend / Workers** | Container/PaaS free or low-cost tiers (e.g., Render, Fly.io, Cloud Run, Cloudflare Workers) | Health check (`/healthz`), graceful shutdown, cold-start budget |
| **Database & Auth** | Managed Postgres / BaaS (e.g., Supabase, Neon, Firebase, Turso) | Connection pooling, automated backups, Row-Level Security (RLS) |
| **Bot Defense & CDN** | Edge WAF / Turnstile / rate-limiting proxy (e.g., Cloudflare Free) | Rate limits on auth/AI routes, bot-probe 404/403 filtering |
| **Monitoring & Logs** | Structured JSON logs in `logs/` + free-tier error/uptime alerts (e.g., Sentry, UptimeRobot) | Alerting on 5xx spikes, latency SLOs, disk/quota thresholds |

---

## 3. Technical SEO, GEO, AEO, AIO & AI-Agent Discoverability Checklist (Team 3 & Team 13 — `004-design-guide` Part 25)

Ensure public web apps and SaaS sites are natively discoverable, crawlable, and accurately understood by search engines, AI answer systems, and authorized browsing agents:

1. **Technical SEO Foundation:** Semantic HTML, logical heading hierarchy, unique page titles & meta descriptions, canonical URLs, Open Graph (`og:*`) + Twitter/X card metadata, clean URLs, and proper HTTP status codes/404s.
2. **Robots.txt & Sitemap:** Serve `/robots.txt` and `/sitemap.xml` intentionally; never block required CSS, JS, or public image assets, and remember **`robots.txt` is not an access-control mechanism** (protect private routes via auth/authz).
3. **Structured Data (Schema.org JSON-LD):** Include valid JSON-LD (`Organization`, `WebSite`, `WebPage`, `Article`, `BreadcrumbList`, `Product`, `Service`, `LocalBusiness`, `SoftwareApplication`, `Person`, `FAQPage`) matching visible page content; validate with Rich Results Test / Schema Markup Validator.
4. **GEO, AEO & AIO Content Structure:** Provide clear entity descriptions, verifiable claims/citations, question-oriented headings with direct answers, comparison tables, FAQs, and consistent terminology—never fabricate authority or stuff keywords.
5. **Optional `/llms.txt` & Markdown Negotiation:** Treat `/llms.txt` (and optional `Accept: text/markdown` docs variants) as an **optional emerging convention**, not a standardized requirement or guarantee of AI indexing; respect crawler policies and never promise rankings or guaranteed AI inclusion.

---

## 4. Mobile & Google Play Publishing & ASO Gate (Team 5, Team 8 & Team 13)

Required before submitting Android/mobile builds to production stores:

1. **Signed Release Artifact:** Signed `.aab` (App Bundle) with Play App Signing enabled and ProGuard/R8 mapping uploaded.
2. **Closed Testing Readiness:** Meet store closed-testing requirements (e.g., 12+ opted-in testers for 14 continuous days on personal developer accounts) with real feedback logged.
3. **Data Safety & Permissions Parity:** Every SDK/permission in `AndroidManifest.xml` / `Info.plist` matches the Store Data Safety & Privacy Policy declarations.
4. **Reviewer Access:** Provide working, non-expiring demo credentials (and 2FA bypass/test OTP instructions) in Store Review Notes.
5. **Android Vitals & Store Assets:** Crash rate < 1.09%, ANR rate < 0.47%, localized title/short description/screenshots, and A/B listing experiment configured.

---

## 5. Performance Marketing, Attribution & Outreach Compliance Gate (Team 13 & Team 12)

Required before launching paid acquisition, conversion tracking, or automated outreach campaigns:

1. **Consent-Gated Tracking & CAPI:** Client-side pixels (`Meta`, `Google`, `LinkedIn`, `TikTok`) and server-side Conversion APIs (**CAPI**) respect user cookie/privacy consent (GDPR/DPDP), deduplicate events via `event_id`, and never forward raw unhashed PII.
2. **UTM & Attribution Integrity:** All paid and campaign links follow a validated UTM schema (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`) wired into `GA4` / CRM attribution.
3. **Landing Page SXO & CWV Gate:** Campaign landing pages pass `LCP <= 2.5s`, `CLS <= 0.1`, mobile responsiveness (`375px+`), and ad-to-headline message match.
4. **Budget & ROAS/CAC Cap (Team 12):** Daily spend limits, target CAC, and break-even ROAS/MER thresholds are approved before ad activation.
5. **Human-Approved Outbound & Anti-Spam:** Email/WhatsApp outreach (`sellbird`, `OpenWA`) includes verified opt-out/unsubscribe, domain SPF/DKIM/DMARC alignment, and explicit human approval prior to sending.