# Privacy and compliance guide

Privacy, consent and legal requirements that dev-studio builds in from the start: cookies, personal data, email, payments, children, app stores and accessibility law. Pairs with the security baseline in `ENGINEERING_STANDARDS.md`. This is a starter copy: add the rules for the regions you build for.

> **Not legal advice.** A practical engineering checklist. Laws differ by country and state and change often; check the current rules (for example, proposed changes to EU cookie rules) before relying on any item. For a real business, or anything handling sensitive data, confirm with a qualified lawyer.
>
> **Portfolio and hobby projects** often fall below the thresholds of laws like the CCPA. Building as if the rules apply is good practice anyway.

## When this guide applies

dev-studio checks these triggers when shaping a project and again at the architecture step. Each "yes" brings in the matching section.

| If the project | See |
|---|---|
| Sets cookies or uses localStorage, sessionStorage or IndexedDB beyond essentials | Cookies and storage |
| Uses analytics, ads, tracking pixels or session replay | Cookies and storage; Notices |
| Has accounts or collects personal data (name, email, IP, location, photos) | Notices; Personal data; Account security |
| Sends email or SMS | Email and messaging |
| Takes payments | Payments |
| Could be used by children | Children |
| Is public-facing | Accessibility law |
| Ships to an app or extension store | Stores |
| Embeds YouTube, maps or social widgets, or loads fonts or scripts from third-party CDNs | Embeds, fonts and CDNs |
| Sends user data to an AI API | AI features |
| Lets users post content | User-generated content |

## Cookies and similar storage

The rules cover device storage in general, not just cookies: localStorage, sessionStorage, IndexedDB, pixels and fingerprinting.

### Classify every item (fill in the inventory below at the architecture step)

| Category | Examples | Consent needed in EU/UK? |
|---|---|---|
| Strictly necessary | Session cookie, CSRF token, load balancer, cart, the consent choice itself, fraud prevention | No, but list them |
| Preferences | Language, theme, remembered UI settings | Usually yes, unless strictly needed for a feature the user asked for (document the reasoning) |
| Analytics | Most product analytics | Yes |
| Marketing | Ad pixels, retargeting, social trackers | Yes |

### EU and UK consent (ePrivacy + GDPR / UK GDPR and PECR)
- **Prior:** non-essential scripts and cookies do not load until consent.
- **Opt-in:** no pre-ticked boxes; scrolling is not consent.
- **Granular:** separate choices per category.
- **Reject as easy as accept:** "Reject all" on the first layer with the same prominence as "Accept all".
- **Informed:** who sets each item, why, for how long.
- **Withdrawable:** a persistent "Cookie settings" link.
- **Recorded:** a consent record (timestamp, policy version, choices, anonymous ID).
- **Re-ask** when purposes or vendors change.
- **No cookie walls** and **no dark patterns.**

### United States (opt-out model)
- **California (CCPA/CPRA):** for businesses above size thresholds; a privacy policy, notice at collection and, if you sell or share personal information (including cross-context behavioral advertising), a "Do Not Sell or Share My Personal Information" link; honor Global Privacy Control as an opt-out.
- **Other states** have similar laws with their own thresholds.
- **Good practice everywhere:** treat `navigator.globalPrivacyControl === true` (or `Sec-GPC: 1`) as an opt-out of non-essential tracking.

### Other regions
Brazil (LGPD), Canada (PIPEDA, Quebec's Law 25), Switzerland (revFADP), Australia, Japan, India (DPDP Act) and others have their own rules. When a project targets a country, note it and check that country's rules.

### How to implement
- **First choice: avoid needing consent.** Cookieless analytics (self-hosted Plausible, Umami or GoatCounter), self-hosted fonts, click-to-load embeds. Confirm for your jurisdiction.
- **If you need non-essential cookies:** an open-source consent manager (vanilla-cookieconsent, Klaro) or a certified CMP; blocked scripts as `<script type="text/plain" data-category="analytics">`; Google Consent Mode v2 for Google tags with EEA users.
- **Cookie attributes:** `Secure`, `HttpOnly` where JS does not need it, `SameSite=Lax` or `Strict`, the shortest sensible lifetime, the `__Host-` prefix for session cookies.
- **The banner is accessible:** keyboard reachable with focus moved to it, labeled for screen readers, meets contrast, does not trap focus.

## Privacy policy and other notices

A privacy policy whenever you collect personal data (analytics, contact forms, accounts, email sign-ups). App stores, extension stores and most sign-in providers require one. It covers: who you are and how to contact you; what you collect and how; why, with the GDPR legal basis for each purpose; who you share it with and international transfers; retention; users' rights and how to use them; children; changes and the effective date.

Also consider terms of service (accounts, user content, paid features), an imprint where required (for example Germany and Austria), and a short notice at each form. Link the policy in the footer and next to every collection point.

## Handling personal data (privacy by design)

| Principle | What to build |
|---|---|
| Data minimization | Only what a feature needs; an age check instead of a birthdate when that is enough |
| Purpose limitation | Use data only for the purpose stated at collection |
| Storage limitation | Retention periods and cleanup jobs (unverified accounts, old logs) |
| Security | HTTPS; encryption at rest for sensitive fields; least privilege; no personal data in logs |
| User rights | Access and export, correction, deletion (cascade or anonymize), objection and consent withdrawal |
| Processors | List vendors that handle user data; real businesses sign DPAs |
| Breaches | Under GDPR, notifiable breaches go to the authority within 72 hours; keep logs good enough to tell what happened |
| Sensitive data | Health, biometrics, religion, precise location, government IDs and similar have stricter rules; fake data only in demos |

## Children

- **US, COPPA:** services aimed at children under 13, or that knowingly collect their data, need verifiable parental consent.
- **EU, GDPR:** the age of digital consent is 13 to 16 depending on the country.
- **UK, Age Appropriate Design Code:** high-privacy defaults for services likely used by under-18s.
- **Demo projects:** do not target children; if the topic might attract them, collect no personal data or add an age gate.

## Email and messaging

- **Transactional email** (receipts, resets, verification) needs no marketing consent.
- **Marketing email:** EU/UK opt-in with double opt-in and a consent record; US CAN-SPAM: identify the sender, a postal address, honest subject lines, a working unsubscribe honored promptly; one-click unsubscribe headers.
- **SMS (US, TCPA):** prior express consent; easy opt-out ("Reply STOP").
- **Deliverability:** SPF, DKIM and DMARC records.

## Payments

- Never touch raw card numbers: a hosted checkout or payment elements keep PCI DSS scope minimal.
- Verify webhook signatures; webhooks are the source of truth for payment status.
- Idempotency: a retried request must not charge twice.
- Strong Customer Authentication (EU, 3-D Secure) through the processor's flow.
- Real stores need terms, refund, shipping and contact pages and tax handling.
- Demos: test mode only.

## Accessibility law

- **US:** the ADA has been applied to public-facing websites and apps; Section 508 covers federal agencies and contractors.
- **EU:** the European Accessibility Act applies since 28 June 2025 to many consumer products and services; microenterprises providing services are exempt.
- **Baseline:** WCAG 2.2 AA (ux-review runs the audit). An accessibility statement page is good practice.

## App stores and extension stores

| Store | Plan for |
|---|---|
| Apple App Store | Privacy policy URL; privacy labels; App Tracking Transparency before cross-app tracking; in-app account deletion; privacy manifests for certain APIs; sign-in rules |
| Google Play | Privacy policy; Data safety form; account deletion in-app and by web link; sensitive-permission justification; current target API level |
| Chrome Web Store | Privacy practices disclosure; single purpose; minimum permissions; limited use of user data |
| Firefox and Edge add-ons | Privacy policy when handling user data; permission justification |
| Steam, itch.io | Privacy policy if you collect data |

## Embeds, fonts and CDNs

Every third-party resource tells that company the visitor's IP address and often sets cookies.
- **Fonts:** self-host them (a German court fined a site for loading Google Fonts from Google's servers without consent).
- **Video:** privacy-enhanced modes and click-to-load with a thumbnail.
- **Maps:** click-to-load or a static image with a link.
- **Social:** plain share links, not widgets.
- **CDN scripts:** prefer bundling; otherwise pin the version and add Subresource Integrity.

## AI features

If the app sends user content to an AI API: disclose the provider and data in the privacy policy; send only what is needed; check the provider's retention and training terms; label AI-generated content; never run model output as code or SQL without validation.

## User-generated content

Terms that set content rules; a report button and moderation tools; rate limits, CAPTCHAs or honeypots on public forms; a takedown process (in the US, a DMCA agent for user uploads at scale); escape and sanitize all user content, with an allow-list for formatted text.

## Account security

- Email verification before sensitive actions.
- Password reset: single-use, short-lived, hashed tokens; the same response whether or not the email exists.
- Passwords: at least 8 characters, no forced complexity or periodic resets, check against breached passwords where possible, allow paste and password managers.
- Optional 2FA (TOTP or passkeys) for anything valuable.
- Login rate limits and backoff.
- Sessions: expiry, "log out everywhere", regeneration on login and privilege change.
- `/.well-known/security.txt` on public sites.

## Templates

### Cookie and storage inventory
| Name | Set by | Category | Purpose | Duration | Consent required? |
|---|---|---|---|---|---|
| `__Host-session` | Us | Strictly necessary | Keeps you signed in | Session / 7 days | No |
| `csrf_token` | Us | Strictly necessary | Protects forms from forgery | Session | No |
| `consent_prefs` | Us | Strictly necessary | Remembers your cookie choices | 6 to 12 months | No |

### Consent record
```json
{ "consent_id": "uuid", "recorded_at": "2026-01-01T12:00:00Z", "policy_version": "2026-01-01",
  "choices": { "necessary": true, "preferences": false, "analytics": true, "marketing": false },
  "method": "banner_accept_selected", "gpc_signal": false }
```

### Privacy policy outline
Who we are and how to contact us · what we collect (by feature) and how · why (purposes and legal basis) · cookies and similar technologies · who we share it with and where it is stored · how long we keep it · your rights and how to use them · children · security · changes and the effective date.

### Data map
| Data item | Feature | Purpose | Legal basis | Stored where | Retention | Shared with | Deletable by user? |
|---|---|---|---|---|---|---|---|
| Email | Accounts | Sign-in, receipts | Contract | Users table | Until account deletion | Email provider | Yes |

## Checklist (copied into the Definition of Done)

- [ ] Cookie and storage inventory complete; nothing non-essential loads before consent (EU/UK); "Reject all" as easy as "Accept all".
- [ ] GPC honored as an opt-out of non-essential tracking.
- [ ] Privacy policy (and terms if needed) written and linked in the footer and at every collection point.
- [ ] Data map complete; only necessary data collected; retention set.
- [ ] Users can export, correct and delete their data (if accounts exist).
- [ ] Fonts self-hosted; embeds click-to-load; CDN scripts pinned with SRI.
- [ ] Email: double opt-in for marketing, unsubscribe works, SPF/DKIM/DMARC set.
- [ ] Payments via hosted checkout; webhooks verified; test mode for demos.
- [ ] Store requirements met (privacy labels, Data safety form, account deletion).
- [ ] No children targeted, or COPPA and GDPR-K handling in place.
- [ ] Account security items in place (if accounts).
