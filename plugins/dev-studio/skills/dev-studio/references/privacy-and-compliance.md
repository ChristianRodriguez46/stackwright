# Privacy and compliance

Load for the phase 1 trigger check, the data map in phase 3 and the privacy lane in phase 6. An owner's own `PRIVACY_AND_COMPLIANCE.md` wins where it differs. Not legal advice: drafts are labeled as drafts.

**Not legal advice.** This is an engineering checklist. Laws differ by country and state and change often: check the current rule on an official source before stating one as fact, and tell the owner to confirm with a qualified lawyer for a real business or sensitive data. Policy drafts are labeled "draft, not legal advice". Build portfolio projects as if the rules apply: it is what employers expect.

Contents: 1 Triggers · 2 Cookies and storage · 3 Personal data · 4 Templates · 5 Review checklist · 6 Other areas

## 1. Triggers (phase 1 and the architecture step)

| If the project | It needs |
|---|---|
| Sets cookies or uses localStorage, sessionStorage or IndexedDB beyond essentials | §2: inventory, consent |
| Uses analytics, ads, pixels or session replay | §2, a privacy policy |
| Has accounts or collects any personal data (name, email, IP, location, photos) | §3, a policy, account security |
| Sends email or SMS | §6 email |
| Takes payments | §6 payments |
| Could be used by children | §6 children |
| Is public-facing | Accessibility: WCAG 2.2 AA (ux-review owns the audit) |
| Ships to an app or extension store | §6 stores |
| Embeds video, maps or social widgets, or loads fonts or scripts from another host | §6 embeds |
| Sends user data to an AI API | §6 AI |
| Lets users post content | §6 user content |

Each "yes" adds items to the architecture and to the phase 6 privacy lane.

## 2. Cookies and similar storage

The rules cover device storage in general, not only cookies.

| Category | Examples | Consent needed (EU, UK) |
|---|---|---|
| Strictly necessary | Session, CSRF token, cart, the consent choice itself | No, but list them |
| Preferences | Language, theme | Usually, unless strictly needed for a feature the user asked for; record the reasoning |
| Analytics | Most product analytics | Yes |
| Marketing | Ad pixels, retargeting | Yes |

Consent that counts: asked before anything non-essential loads; opt-in with nothing pre-ticked; a choice per category; **"Reject all" on the first layer with the same prominence as "Accept all"**; says who sets what, why and for how long; a lasting "Cookie settings" link to change it; a stored consent record; asked again when purposes change. No cookie walls and no dark patterns.

Elsewhere many laws are opt-out: honor the **Global Privacy Control** signal (`navigator.globalPrivacyControl` or the `Sec-GPC: 1` header) as an opt-out of non-essential tracking in every project.

**First choice: avoid needing consent.** Cookieless self-hosted analytics, self-hosted fonts, click-to-load embeds. If consent is needed, use an established open-source consent manager, mark blocked scripts so they run only after consent, and make the banner itself accessible (keyboard, focus moved to it, labeled, contrast, no trap).

Cookie attributes: `Secure`, `HttpOnly` unless script must read it, `SameSite=Lax` or `Strict`, the shortest sensible lifetime, the `__Host-` prefix for session cookies.

## 3. Personal data

| Principle | What to build |
|---|---|
| Minimization | Only what a feature needs. No "might be useful later" fields |
| Purpose limitation | Use data only for the purpose stated at collection |
| Storage limitation | Retention periods and cleanup jobs |
| Security | HTTPS; encryption at rest for sensitive fields; least privilege; no personal data in logs |
| User rights | Export, correction, deletion (cascade or anonymize), withdrawing consent |
| Processors | List every vendor that handles user data |
| Sensitive data | Health, biometrics, precise location, government ids and the like: avoid in portfolio projects, or fake data only |

A privacy policy is needed whenever personal data is collected. Link it in the footer and beside every collection point, with a one-line notice at each form.

Account security: email verification before sensitive actions; reset tokens single-use, short-lived and hashed, with the same response whether or not the address exists; a minimum length with no forced complexity, paste allowed; login rate limits; session expiry and "log out everywhere"; optional two-factor for anything valuable.

## 4. Templates

Cookie and storage inventory:

| Name | Set by (us or vendor) | Category | Purpose | Duration | Consent required |
|---|---|---|---|---|---|

Data map:

| Data item | Feature | Purpose | Legal basis | Stored where | Retention | Shared with | Deletable by user |
|---|---|---|---|---|---|---|---|

Consent record: a random id, timestamp, policy version, the choice per category, the method, the GPC signal. Link it to an account only when signed in.

Privacy policy outline: who we are and contact; what we collect and how; why, with the legal basis; cookies; who we share with and where it is stored; how long we keep it; your rights and how to use them; children; security; changes and the effective date.

## 5. Review checklist (phase 6)

- [ ] Inventory complete; nothing non-essential loads before consent; reject as easy as accept; a "Cookie settings" link exists.
- [ ] GPC honored.
- [ ] Privacy policy (and terms if needed) drafted, labeled a draft, linked in the footer and at collection points.
- [ ] Data map complete; only necessary data; retention set.
- [ ] Export, correct and delete work (accounts).
- [ ] Fonts self-hosted; embeds click-to-load; CDN scripts pinned with Subresource Integrity.
- [ ] Email: double opt-in for marketing, unsubscribe works, SPF, DKIM and DMARC set (if sending).
- [ ] Payments through hosted checkout; webhooks verified; test mode for portfolio work.
- [ ] Store requirements met (privacy labels or data-safety form, account deletion).
- [ ] No children targeted, or the handling for them is in place.
- [ ] Account security items in place.

Browser evidence for the first and sixth items comes from browser-qa (no third-party requests on load, storage before and after consent).

## 6. Other areas, in brief

- **Email:** transactional mail needs no marketing consent. Marketing mail needs opt-in (double opt-in in the EU and UK), a sender identity and postal address, and a working one-click unsubscribe.
- **Payments:** never touch raw card numbers; hosted checkout only; verify webhook signatures and treat the webhook, not the redirect, as the source of truth; idempotent retries; test mode only for portfolio projects, with the test cards in the README.
- **Children:** do not target them. If the topic could attract them, collect no personal data or add an age gate.
- **Stores:** a privacy-policy URL, the store's privacy disclosures, in-app account deletion where accounts exist, minimum permissions.
- **Embeds, fonts, CDNs:** every third-party request tells that company the visitor's IP. Self-host fonts; click-to-load video and maps; plain share links instead of widgets; bundle scripts, or pin and add an integrity hash.
- **AI features:** disclose the provider and the data sent; send only what is needed; check retention and training terms; label generated content; never run model output as code or SQL without validation.
- **User content:** terms, a report button, a review queue, rate limits or a honeypot on public forms, a takedown process, and allow-list sanitizing for formatted text.
