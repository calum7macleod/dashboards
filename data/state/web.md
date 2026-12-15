# Web - start pack (calummacleod.com)
Updated: 15 Dec 2026 · Repo: calum7macleod/site (private) · Spec: CLAUDE.md in that repo · Never read crm-inbox.

## Live
- Production: old WordPress site, untouched. Nothing of the new site is in public_html. WordPress stays until Calum says "launch".

## On preview (https://preview.calummacleod.com/ - password-protected, noindex, login set by Calum in GitHub secrets)
- Branch v1-foundations. Pipeline proven 15 Dec 2026: GitHub Actions run green, server answers 401 Basic "Preview", .htpasswd 403. Calum's own login test: not yet confirmed.
- Phase 1 holding index + three design directions, each on Home and /projects/hudayriyat-golf-estates/:
  - /directions/a/ The Property Desk - Pagella + Montserrat, cream / dark green / gold rules
  - /directions/b/ The Register - Newsreader + IBM Plex Sans, charts lead
  - /directions/c/ Skin in the Game - Montserrat 800 caps + Source Serif 4, his position first, sources in the margin
- Round two (15 Dec, after Calum's feedback: header rule, small gold caps, name and menu treatment and colours all read as AI-made; start again, any colours): Home only at /directions/d/ The Meter (register total hero; Big Shoulders + Instrument Sans; navy, orange, teal), /directions/e/ The Statement (bold claim hero, name as masthead; Bodoni Moda + Hanken Grotesk; oxblood, blush), /directions/f/ The Chart (island bubble-map hero, side rail menu; Bricolage Grotesque; petrol, sand, coral).
- Copy: Calum does not want any wording that reads as Claude-written. Plan: he sends voice notes answering five questions; copy is rebuilt from his phrasing.
- Waiting for Calum's pick. Web's recommendation: B's structure with C's position-first disclosure block (or B as-is).
- Checks on last push: build, astro check 0 errors, link check 106 links 0 broken, Lighthouse mobile (local) perf 97-100, a11y 91-100 before contrast/tap fixes, best practices 100, LCP 0.8-0.9s, CLS 0. SEO scores 66 on preview only because of the deliberate noindex.

## Deploy facts (full detail in site CLAUDE.md section 13)
- SiteGround, SSH host ssh.calummacleod.com port 18765. Preview is one slot: last branch pushed.
- Secrets set by Calum: SG_HOST, SG_USER, SG_PORT, SG_SSH_KEY, SG_SSH_PASSPHRASE, SG_PREVIEW_PATH, PREVIEW_USER, PREVIEW_PASSWORD. Not set on purpose: SG_PRODUCTION_PATH (added only at launch).
- Production deploy = manual workflow run on main with "launch" typed. To do: add Calum as required reviewer on the GitHub "production" environment.

## Next three
1. Calum picks a direction -> Phase 2: nine v1 pages + privacy in that direction.
2. Answers to h0192 (HGE handover, service charge, phase table, Phase 2 status, NOC fee, geo, ADREC mapping).
3. Form route proposal for SiteGround (PHP mail handler on the host vs a relay) - needs Calum's go before wiring.

## Open questions for Calum
- Headshot file did not arrive on 15 Dec - re-attach.
- Approve or reword the HGE verdict line and "My take" (marked "draft wording" on the page).
- Real buyer questions for the HGE FAQ (none invented; section shows "awaiting content").
- Footer TBCs from brokerage compliance: ADREC broker licence, broker registration, Dubai BRN.
- His position on DAMAC Lagoons, if direction C is chosen (shows "Position TBC").
- Preview: one slot OK, or per-branch folders?

## Shot list (one shoot)
1. Headshot, plain background, 4:5 and 1:1 crops (have one - re-send).
2. Calum on Hudayriyat Island, golf course behind, landscape 16:9.
3. Calum at the Golf Estates site or sales centre, portrait 4:5.
4. Tara Park site from street level, with him in frame (his own unit's building if allowed).
5. Reviewing a plan or SPA at a desk, hands and document, no client names visible.
6. Wide establishing shots without him: Hudayriyat bridge approach, Reem skyline, Saadiyat beach road - for area pages.
7. A cut-out portrait on plain backdrop, matching the reel covers.

## Old site (sitemap pulled 15 Dec 2026)
/, /damac-lagoons/, /contact/, /damac-lagoons-exclusive/, /exclusive-damac-lagoons-insights/, /sellers-guide-insights/, /move-in-guide-insights/, /podcast/, /uk-businesses/, /dubai-real-estate/, /sample-page/, /should-you-live-at-damac-lagoons/, /moving-into-damac-lagoons/, /category/lagoons-insights/. Redirect rules are in the site repo public/.htaccess.

## AI citation log (monthly, first Monday)
Not started - nothing is public yet. First run after launch. Ten target queries to be fixed in Phase 2 keyword research.
| Date | Query | Engine | Cited us? | Who is cited | What we change |
|---|---|---|---|---|---|
