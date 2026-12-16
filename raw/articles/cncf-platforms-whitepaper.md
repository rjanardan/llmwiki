---
source_id: cncf-platforms-whitepaper
source_url: https://tag-app-delivery.cncf.io/whitepapers/platforms/
title: "CNCF Platforms White Paper"
org: "CNCF TAG App Delivery"
ingested: 2026-12-16
sha256: 04457ec0ee526d56d1a6a47983a04106a7e62e8cacb6686880c78d04b9d98077
---
# CNCF Platforms White Paper

[Download PDF](https://github.com/cncf/tag-app-delivery/raw/main/platforms-whitepaper/v1/assets/platforms-def-v1.0.pdf)

[Version info](https://github.com/cncf/tag-app-delivery/tree/main/platforms-whitepaper/README.md)

## Introduction

Inspired by the cross-functional cooperation promised by DevOps, platform
engineering has begun to emerge in enterprises as an explicit form of that
cooperation. Platforms curate and present foundational capabilities, frameworks
and experiences to facilitate and accelerate the work of internal customers such
as application developers, data scientists and information workers. Particularly
in cloud computing, platforms have helped enterprises realize values long
promised by the cloud like fast product releases, portability across
infrastructures, more secure and resilient products, and greater developer
productivity.

This paper intends to support enterprise leaders, enterprise architects and
platform team leaders to advocate for, investigate and plan internal platforms
for cloud computing. We believe platforms significantly impact enterprises’
actual value streams, but only indirectly, so leadership consensus and support
is vital to the long-term sustainability and success of platform teams. In this
paper we’ll enable that support by discussing what the value of platforms is, how
to measure that value, and how to implement platform teams that maximize it.

1. Why platforms?
2. What is a platform
3. Attributes of successful platforms
4. Attributes of successful platform teams
5. Challenges when implementing platforms
6. How to measure the success of platforms
7. Capabilities of platforms

## Why platforms?

Platforms and platform engineering are a popular topic in today’s cloud computing world.
Before diving into definitions, techniques, and measurements for platform building, it
is important to first explore the value platforms provide that’s driving this
well-deserved attention.

Process improvements over the past 2-3 decades have significantly increased the
agility of software application and product teams, offering them flexible services
for both infrastructure like compute, network and storage as well as developer
services like builds, tests, delivery and observability. This autonomy and process
improvement has also had the effect of gradually shifting more and more responsibility
for supporting services to product teams, forcing them to spend more and more time
and cognitive energy on infrastructure concerns and reducing their time to produce
value relevant to their organization.

The desire to refocus delivery teams on their core focus and reduce duplication of
effort across the organisation has motivated enterprises to implement platforms for
cloud-native computing. By investing in platforms, enterprises can:

1. Reduce the cognitive load on product teams and thereby accelerate product
development and delivery
2. Improve reliability and resiliency of products relying on platform
capabilities by dedicating experts to configure and manage them
3. Accelerate product development and delivery by reusing and sharing platform
tools and knowledge across many teams in an enterprise
4. Reduce risk of security, regulatory and functional issues in products and
services by governing platform capabilities and the users, tools and processes
surrounding them
5. Enable cost-effective and productive use of services from public clouds
and other managed offerings by enabling delegation of implementations to those
providers while maintaining control over user experience

These benefits accrue in part because just a few platform teams serve many
product teams, multiplying their impact; in part because platform teams
consolidate management of common functionality, facilitating governance; and in
part because platform teams emphasize user interfaces and experiences above all
else.

A team of platform experts not only reduces common work demanded of product
teams but also optimizes platform capabilities used in those products. A
platform team also maintains a set of conventional patterns, knowledge and tools
used broadly across the enterprise; enabling developers to quickly contribute to
other teams and products built on the same foundations. The shared platform
patterns also allow embedding governance and controls in templates, patterns and
capabilities. Finally, because platform teams corral providers and provide
consistent experiences over their offerings, they enable efficient use of public
clouds and service providers for foundational but undifferentiated capabilities
such as databases, identity access, infrastructure operations, and app
lifecycle.

## What is a platform

A platform for cloud-native computing is an integrated collection of
capabilities defined and presented according to the needs of the platform’s
users. It is a cross-cutting layer that ensures a consistent experience for
acquiring and integrating typical capabilities and services for a broad set of
applications and use cases. A good platform provides consistent user experiences
for using and managing its capabilities and services, such as Web portals,
project templates, and self-service APIs.

According to Atlassian \[

[... middle omitted — see footer ...]

| Application observability | Instrument applications, gather and analyze telemetry and publish info to stakeholders. | OpenTelemetry, Jaeger, Prometheus, Thanos, Fluentd, Grafana, OpenCost |
| Infrastructure services | Run application code, connect application components and persist data for applications | Kubernetes, Kubevirt, Knative, WasmEdge, KEDA<br>CNI, Istio, Cilium, Envoy, Linkerd, CoreDNS<br>Rook, Longhorn, Etcd |
| Data services | Persist structured data for applications | TiKV, Vitess, SchemaHero |
| Messaging and event services | Enable applications to communicate with each other asynchronously | Strimzi, NATS, gRPC, Knative, Dapr |
| Identity and secret services | Ensure workloads have locators and secrets to use resources and capabilities. Enable services to identify themselves to other services | Keycloak, Dex, External Secrets, SPIFFE/SPIRE, Teller, cert-manager |
| Security services | Observe runtime behavior and report/remediate anomalies. Verify builds and artifacts don't contain vulnerabilities. Constrain activities on the platform per enterprise requirements; notify and/or remediate aberrations | Falco, In-toto, KubeArmor, OPA, Kyverno, Cloud Custodian |
| Artifact storage | Store, publish and secure built artifacts for use in production. Cache and analyze third-party artifacts. Store source code. | ArtifactHub, Harbor, Distribution, Porter |

## Feedback

Was this page helpful?

Glad to hear it! Please [tell us how we can improve](https://github.com/cncf/tag-app-delivery/issues/new).

Sorry to hear that. Please [tell us how we can improve](https://github.com/cncf/tag-app-delivery/issues/new).

[capture note] Truncated capture: head and tail of the source page only. Middle content not retained. Read the source URL above for the full page.
