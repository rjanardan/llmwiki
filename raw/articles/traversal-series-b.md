---
source_id: traversal-series-b
source_url: https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre
title: "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE"
org: "Traversal"
ingested: 2026-12-16
sha256: dc6088670ca008c2b65e7d01f282cb6482e6d339d9e159106c0d25a87cb4abed
---
# We’ve Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE

![](https://cdn.prod.website-files.com/69b7cf82f441917cfe884de9/69d6a71db34f2d59c4bc0230_resource-hero.avif)

/

[Resources](https://www.traversal.com/resources)

/

[Blog](https://www.traversal.com/blog)

When we started Traversal, we believed AI could fundamentally change how software operates in production. Getting there would require rethinking how AI understands complex systems and reasons about why they fail.

Today, that challenge is becoming more urgent than ever.

Coding agents have transformed the "inner loop" of the software development lifecycle (SDLC). A [recent survey](https://venturebeat.com/data/the-share-of-developers-using-ai-to-write-half-or-more-code-jumped-from-12-to-42-yoy-in-latest-bairesdev-survey) found 42% of developers now use AI to write a majority of their code, up from 12% last year. The catch is 52% now are spending more time debugging the code once it hits production and interacts with the larger system.

Enterprises bought coding agents expecting faster delivery and leaner engineering costs. But more code has meant more complexity to manage, and more opportunities for software reliability issues and incidents. Unplanned outages cost Global 2000 companies a combined [$600 billion in 2026, up 50% in two years](https://www.splunk.com/en_us/pdfs/gated/ebooks/the-hidden-costs-of-downtime-2026.pdf). And production's growing complexity demands more and more engineering time just to understand and maintain it, eroding the ROI of AI-assisted development.

**Today, we're announcing $120 million in Series B funding at a $1 billion valuation to accelerate our work toward self-driving production, closing the loop between writing code and keeping it running.** The round was co-led by Kleiner Perkins, Redpoint Ventures, and Khosla Ventures, with significant participation from Sequoia and Battery Ventures. And we’re proud that Kleiner Perkins and Sequoia doubled down on earlier investments.

## Rethinking how AI understands production

Three of us came to Traversal from academic research in causal machine learning and reinforcement learning, at MIT, Berkeley, Columbia, and Cornell. We'd spent over a decade studying how machines can learn cause and effect from complex data.

As we explored where that research could have the greatest real-world impact, software reliability stood out. In particular, incident root cause analysis, one of the hardest problems in applied AI, carries immediate stakes for financial institutions, healthcare systems, critical infrastructure, and really any organization where engineers urgently need to know why a system went down, and more importantly, how to fix it.

At its core, investigating an incident is a causal reasoning problem. Thousands of things happen at once, and engineers must isolate the specific chain of events behind a failure. It's like finding a needle in a haystack... except the haystack is filled with fake needles.

Two challenges stood in the way of AI doing this reliably.

**First, production data wasn't built for AI agents.** Observability tools serve humans looking at dashboards: fixed views, narrow queries, and only as much data as a person can read. Agents need to query flexibly and at a far larger scale, pulling huge volumes of logs, metrics, and traces and connecting them to services, infrastructure, code, and changes as an investigation unfolds.

**Second, correlation isn’t causation.** LLMs learn what tends to occur together, not what causes what. When an incident fires dozens of signals at once, a model picks the most plausible-sounding story and mistakes correlation for cause. Root-causing requires real hypothesis testing: ruling things out, checking the timing, and reconstructing the causal path through the dependency graph.

At enterprise scale, both get harder: petabytes of telemetry across thousands of constantly changing services, with context scattered across code, deployment histories, incident records, and tribal knowledge.

As Alex Palcuie, SRE Lead at Anthropic, put it:

> "We can't trust LLMs for incident response… The problem is its inability to step back and start discerning between causation and correlation... For us humans, it is hard as well."


[... middle omitted — see footer ...]


AI Site Reliability Engineering

Karim Itani

&

Cagatay Berilgen

[![A change path is checked at the edge of production, and a risky branch is stopped before it crosses.](https://cdn.prod.website-files.com/69b7d15e970d88f7a10898a6/6b17260d38e1ea7e884ee2cc_how-to-reduce-the-frequency-of-outages-900.avif)\
\
Dec 7, 2026\
\
**How Can We Reduce the Frequency of Outages? Start Where Changes Enter Production**](https://www.traversal.com/blog/reduce-frequency-of-outages)

Incident Management

Traversal

[![The software development lifecycle as an infinity loop, with Traversal covering Test, Deploy, and Maintain.](https://cdn.prod.website-files.com/69b7d15e970d88f7a10898a6/6b09fb56b08e8ed03ed9f7c7_devops-infinity-loop-900.avif)\
\
Nov 30, 2026\
\
**Traversal Closes the Outer Loop of the SDLC, Powering Reliability End-to-End**](https://www.traversal.com/blog/traversal-closes-the-outer-loop-of-the-sdlc-powering-reliability-end-to-end)

AI Site Reliability Engineering

Traversal

[![Diagram of outage triage: an outage splits into a reliability track that checks a recent change and its blast radius, and a security track, and both lead to one root cause.](https://cdn.prod.website-files.com/69b7d15e970d88f7a10898a6/6b08a22ebde46c1bc42f8e0d_outage-or-cyberattack-first-hour-triage-900.avif)\
\
Nov 26, 2026\
\
**Outage or Cyberattack? How to Triage a Major Outage in the First Hour**](https://www.traversal.com/blog/outage-or-cyberattack-triage)

Incident Management

Traversal

──────── [TRUNCATED] ────────
Showing 4,297 chars (head) + 1,484 chars (tail) of 12,396 total clean characters.
Full text saved to: /home/jana/.hermes/cache/web/www.traversal.com-24f37106e8.md
To read the omitted middle: read_file path="/home/jana/.hermes/cache/web/www.traversal.com-24f37106e8.md" offset=43 limit=200  (the file is the complete page; raise/lower offset to page through it).
─────────────────────────────
