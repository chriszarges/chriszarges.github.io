# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Hiring teams for entry-level IT support and security roles, in two passes:

- **Recruiters and screeners (primary).** Often non-technical, skimming many candidates quickly. They need to see the fit, the hard numbers, and a way to reach Christopher within the first screen or two.
- **IT hiring managers (secondary).** Technical readers who go deeper into the projects and case studies to judge how Christopher troubleshoots and documents his work.

## Product Purpose

The personal site of Christopher Zarges, an IT student at Ensign College (4.0 GPA, expected 2028) looking for a full-time, entry-level IT support role on the way to cybersecurity. It makes the case that his work as a psychiatric technician on a secure forensic unit, as a construction equipment operator, and in door-to-door solar sales already covers the core of help-desk work.

Success means either:

- a visitor sends an email or LinkedIn message, or
- the site backs up an application he already sent and helps turn it into an interview.

## Positioning

Not a career changer who's starting over: each past role is translated into IT terms (crisis de-escalation as incident response, fleet repairs as root-cause analysis, patient-record confidentiality as security policy compliance and audit readiness). No other candidate can honestly claim this combination: secure forensic hospital work with zero privacy violations across four audits, trades troubleshooting without on-site support, and explaining technology in plain language to the public.

## Operating Context

- Reached from job applications, LinkedIn, and a resume link, usually on a laptop between other candidates, sometimes on a phone.
- Single home page plus hand-written case-study pages (first one: `docs/ad-domain-join/`, an Active Directory lab on AWS EC2 for IT 125).
- Hosted on GitHub Pages at chriszarges.github.io, served from `/docs`.

## Capabilities and Constraints

- All home-page copy lives in `content.py`; `build.py` (Python standard library only) renders `docs/index.html`. Keep it Python-only with no dependencies: no npm, no frameworks, no build tooling beyond `python3 build.py`.
- Case-study pages under `docs/` are hand-written HTML that `build.py` does not touch.
- `assets/site.js` adds public GitHub repos automatically on the live site below the featured ones (`HIDDEN_REPOS` excludes some) and powers the copy-email button.
- Light and dark themes both exist.
- **Open:** there is no resume/CV download on the site yet, although backing up applications is a stated goal.

## Brand Commitments

- Name: Christopher Zarges (short form Chris Zarges). Email chris_zarges@icloud.com, GitHub `chriszarges`, LinkedIn `christopherzarges`.
- Voice: plain, first person, calm and concrete; numbers over adjectives. Written for non-technical readers without talking down to technical ones.
- The "translate past jobs into IT terms" idea is the site's core argument and must survive any redesign.

## Evidence on Hand

- Confirmed figures in `content.py`: 4.0 GPA; 0 privacy violations across 4 biannual audits; 22 patients' records safeguarded; 4+ incidents defused per shift; 3-truck fleet; ~200 jobs documented a year, 6 contractors, 45 projects; 59 leads → 41 appointments → 24 contracts (58%).
- Work history, education, certifications (Technical Support Engineering certificate in progress, SIT/CPI, CDL-A, OSHA 10, BLS), and skills in `content.py`.
- Projects: Every Cent (budgeting app, demo copy with made-up data), the AD domain-join case study with screenshots in `docs/ad-domain-join/`, CS104-VitalLink, and this site.
- **Absent, never fabricate:** testimonials, references, employer logos, extra metrics, certifications not yet earned, or claimed job offers.

## Product Principles

1. **Fit in the first glance.** A recruiter should understand the role he wants, why he fits, and how to contact him without scrolling far.
2. **Translate, don't apologize.** Present past roles as IT experience in other settings, not as a detour.
3. **Only real numbers.** Every figure must come from `content.py` as confirmed by Christopher.
4. **Proof for the deeper reader.** Case studies show the actual troubleshooting process (problem, cause, fix), so a hiring manager can judge his method.
5. **Privacy is part of the pitch.** Nothing from the hospital beyond what is already written: no patient details, no facility images, nothing that could identify anyone. Screenshots blur account and instance details.
