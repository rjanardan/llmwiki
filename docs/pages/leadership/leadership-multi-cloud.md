---
title: "Multi-cloud, sovereignty and exit cost"
type: Leadership
slug: leadership-multi-cloud
summary: "Why multi-cloud is chosen, what it actually costs, and the regulatory pressures that push decisions in both directions."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, cloud, sovereignty, risk]
sources: [flexera-blog-2026, prosperops-flexera-2026, cncf-survey-2025, gartner-it-spending-2027, cncf-platforms-whitepaper, platformeng-maturity-2026, cncf-heterogeneous, k8s-wg-device-management, kubesense-ai-sre, k8s-wg-device-management]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/leadership/leadership-vendor-and-build-vs-buy.md
  - type: uses
    target: /pages/workflows/cluster-provisioning.md
  - type: uses
    target: /pages/leadership/leadership-budgeting-and-unit-economics.md
---

# Multi-cloud, sovereignty and exit cost

> Why multi-cloud is chosen, what it actually costs, and the regulatory pressures that push decisions in both directions.

## What exists today

Multi-cloud in practice is rarely a deliberate architectural choice; it is the residue of acquisitions, regional requirements and one business unit's preference. Where it is deliberate, the drivers are negotiating leverage, customer or regulatory residency requirements, and resilience against a single provider's outage or policy change. The costs are real: duplicated platform capabilities, two identity and networking models, doubled compliance evidence, and a skills split inside a team of a few dozen people.

Scale makes the exposure concrete: Flexera's 2026 data puts 76% of large enterprises above USD 5 million per month in cloud spend, with 68% still ranking cost optimisation as their top priority and estimated waste flat at 29%.[^flexera-blog-2026][^prosperops-flexera-2026] The earlier heterogeneity analysis in this wiki applies on the technical side: CNCF's platform posts describe AI workloads as multi-resource pipelines, and the Device Management working group's Dynamic Resource Allocation work is a Kubernetes-level abstraction precisely because provider-native accelerator APIs differ.[^cncf-heterogeneous][^k8s-wg-device-management]

## Where AI changes it

Two opposing pressures. Consolidation: 66% of organisations hosting generative AI models use Kubernetes for some or all inference, which makes Kubernetes the portability layer and reduces the pressure to build two of everything; only 7% deploy models daily, so the mature multi-cloud AI workload pattern is not yet established.[^cncf-survey-2025] Fragmentation: GPU capacity shortages and hardware cost inflation (Gartner reports data-centre systems at USD 879 billion in 2026 and memory prices more than doubling, expected to persist through 2027) push procurement toward whoever has capacity, which is a multi-cloud force.[^gartner-it-spending-2027]

## Research and frameworks

Sovereignty and regulatory requirements are the strongest legitimate driver of provider diversity, particularly for public-sector and regulated enterprises. The CNCF Platforms White Paper's portability claim is the relevant technical argument, but portability of containers is not portability of the operational model; a second provider means a second identity, network and observability stack.[^cncf-platforms-whitepaper]

## Companies piloting

No named enterprise published a multi-cloud platform case in the sources read. Vendor comparisons of provider-native operations agents note that each agent works best inside its own estate, which is itself evidence of the lock-in risk.[^kubesense-ai-sre]

## Funding and market

Cost pressure dominates: platform teams that cannot explain duplicated spend per provider are exposed in budget reviews. Expect providers to sell bundles (committed spend plus AI capacity plus agents) that make switching more expensive.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect organisation-wide commitments to "cloud exit strategy" documents and per-workload exit costs (tested, not asserted).
- Kubernetes-native abstractions (DRA, gateway APIs) become the stated portability argument in architecture reviews.[^k8s-wg-device-management]
- Sovereignty requirements surface in AI platform designs (where model inference runs, where data rests).

## Open questions

- What is a realistic cost of exit for an enterprise platform? No public benchmark.
- Does having two providers actually reduce risk when the operational tooling is provider-specific?

## Sources

[^flexera-blog-2026]: Flexera, "Cloud cost management isn't just about cutting waste: What 5 years of Flexera's State of the Cloud data reveals", https://www.flexera.com/blog/finops/cloud-cost-management-trends/. Retrieved 2026-12-16 (secondary).
[^prosperops-flexera-2026]: ProsperOps, "Flexera's 2026 State of the Cloud Report: 5 Essential FinOps Takeaways", https://www.prosperops.com/blog/flexeras-2026-state-of-the-cloud-report-takeaways/. Published 2026. Retrieved 2026-12-16 (secondary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^gartner-it-spending-2027]: Gartner, "Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion", https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion. Published 2026-10-21. Retrieved 2026-12-16 (secondary).
[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [leadership-vendor-and-build-vs-buy](leadership-vendor-and-build-vs-buy.md)
- `uses` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `uses` → [leadership-budgeting-and-unit-economics](leadership-budgeting-and-unit-economics.md)
