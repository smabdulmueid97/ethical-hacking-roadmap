# Ethical Hacking Roadmap

![Python](https://img.shields.io/badge/Python-3.11-blue) ![Licence](https://img.shields.io/badge/Licence-MIT-green) ![PRs](https://img.shields.io/badge/PRs-Welcome-brightgreen)

I am Nevo, an AI engineer learning security in public. This roadmap records my study plan across 7 phases and 5 specialisation tracks. I claim no security certification and no client penetration testing work. My edge is AI application security, with prompt injection testing, secret scanning and LLM output review in Track D.

## Legal and authorised testing only

Test only systems you own, lab systems you built, or systems with written permission from the owner. Unauthorised testing can break laws in many countries and can harm people who rely on the system. Keep every exercise in an isolated lab or a training platform that invites testing. Stop at once when scope, ownership or permission looks unclear. This repository teaches methodology, lab setup, tool categories, reporting and detection. It contains no exploit payloads, no bypass steps, no credential theft steps and no malware.

## How to use this roadmap

1. Start with [Phase 0](phases/phase-0-lab-linux-networking.md) and build the isolated lab first.
2. Study 10 hours each week and finish each gate before moving on.
3. Write defender notes beside every lab exercise, with logs named each time.
4. Publish lab case studies with scope and limits stated in the first paragraph.

## Phases

1. [Phase 0 Lab Linux and Networking](phases/phase-0-lab-linux-networking.md) takes 8 to 10 weeks.
2. [Phase 1 Programming](phases/phase-1-programming.md) takes 6 to 8 weeks.
3. [Phase 2 Recon Methodology and Scope](phases/phase-2-recon-methodology-scope.md) takes 6 weeks.
4. [Phase 3 Web Application Testing](phases/phase-3-web-app-testing.md) takes 10 to 12 weeks.
5. [Phase 4 Network and Active Directory Lab](phases/phase-4-network-active-directory-lab.md) takes 8 to 10 weeks.
6. [Phase 5 Cloud Containers and AI Security](phases/phase-5-cloud-containers-ai-security.md) takes 8 to 10 weeks.
7. [Phase 6 Reporting and Portfolio](phases/phase-6-reporting-portfolio.md) takes 4 to 6 weeks.

## Specialisation tracks

1. [Track A Web Application Security](specialisations/track-a-web-appsec.md) builds depth in web and API testing.
2. [Track B Network and Active Directory Lab](specialisations/track-b-network-ad-lab.md) builds identity and logging skill.
3. [Track C Cloud Security](specialisations/track-c-cloud-security.md) builds cloud identity and container skill.
4. [Track D AI and LLM Security](specialisations/track-d-ai-llm-security.md) builds the AI security edge.
5. [Track E Blue Team Detection](specialisations/track-e-blue-team-detection.md) builds detection engineering skill.

## Guides and resources

1. [Home lab guide](guides/home-lab.md) covers 3 cost tiers from an 8GB laptop upward.
2. [Study schedules](guides/study-schedules.md) covers 10, 20 and 35 hour weeks.
3. [Certification comparison](guides/certifications.md) compares hands on value without invented prices.
4. [Official resources](resources/official-links.md) lists free sources on official domains.
5. [Master roadmap](master-roadmap.md) shows the full order on 1 page.
6. [Diagrams](diagrams/roadmap-map.md) shows the map, lab network and testing flow.

## Install in 30 seconds

Clone the repository, then run the documentation checker with Python 3.11 or newer. The checker reads markdown files and sends no network traffic.

```bash
python3 tools/check_docs.py
python3 -m pytest -q
```

## Rules

1. Written permission comes before any test outside your own lab.
2. Isolated networks hold every target machine in this roadmap.
3. Defender logs get reviewed in every phase, with notes kept for 30 days.
4. Reports state scope, limits, evidence, impact, fix and retest result.
5. Public posts use lab screenshots only, with secrets and personal data removed.

## Layout

```text
phases/            7 phase files with gates and defender views
specialisations/   5 track files for depth after the core phases
guides/            home lab, schedules and certification notes
resources/         official free links only
diagrams/          5 Mermaid diagrams
tools/             documentation checker
tests/             automated documentation tests
```

## Status

Status on 15 Dec 2026 is a learning roadmap with 7 phases, 5 tracks, 5 diagrams and automated documentation tests. Lab reports and case studies will land as each gate passes. Stars, forks and corrections from working security engineers are welcome.
