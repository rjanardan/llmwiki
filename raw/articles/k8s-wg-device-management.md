---
source_id: k8s-wg-device-management
source_url: https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/
title: "Spotlight on WG Device Management"
org: "Kubernetes"
ingested: 2026-12-16
sha256: fef7b1c1ad18e5008a6401adec862a194b9828eee3e4e6255bd3b8232427e31f
---
# Spotlight on WG Device Management

By **Natalie Fisher** \|
Wednesday, June 24, 2026

The rising popularity of AI, Edge, and Telecommunications workloads on Kubernetes has led to new requirements for hardware management. We now need hardware specification beyond CPU time and memory allocations. This includes allocating GPUs, TPUs, network interfaces, and other hardware, sometimes after pod start and occasionally through time-sharing.

Efficiently managing this specialized hardware is the mission of the **[Device Management Working Group](https://www.kubernetes.dev/community/community-groups/wg/device-management/)**. Their cornerstone project, **[Dynamic Resource Allocation (DRA)](https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/)**, recently graduated to GA, marking a fundamental shift in how the project handles hardware-intensive workloads at scale.

In this spotlight, we sit down with working group chairs **[Kevin Klues](https://github.com/klueska)**, **[Patrick Ohly](https://github.com/pohly)**, and
**[John Belamaric](https://github.com/johnbelamaric)** to discuss the limitations of the legacy device model,
the _NP-hard_ challenges of scheduling, and how they’re building a more programmable, hardware-aware future for Kubernetes.

## Introducing Device Management

**Natalie Fisher: Can you introduce yourself, your role, and how you got involved in the Device Management Working Group?**

**Kevin Klues:** My name is Kevin Klues. I am a Distinguished Engineer at NVIDIA. I have been a co-chair of the device management working group since its inception at Kubecon EU 2024. I have also been involved with DRA (the working group's primary deliverable) since its inception in 2019 / 2020.
I have also been a kubelet maintainer since 2019, with a focus on its device manager, CPU manager, and topology manager subcomponents. The challenges we saw with using these components for workloads that relied on external accelerators (e.g., GPUs) are what triggered us to start working on DRA in the first place.

**Patrick Ohly:** I am a Principal Engineer at Intel. In Kubernetes, I am a Tech Lead for [SIG Testing](https://www.kubernetes.dev/community/community-groups/sigs/testing/) and [SIG Instrumentation](https://www.kubernetes.dev/community/community-groups/sigs/instrumentation/) and co-chair of the Device Management WG. I was co-chair of the WG Structured Logging and a member of the Steering Committee. Some of my early contributions to Kubernetes include [ephemeral CSI volumes](https://kubernetes.io/docs/concepts/storage/ephemeral-volumes/) and storage capacity tracking, so I had some experience with API design, implementation, and scheduling. We knew that introducing a major new API for accelerators would be hard. Somewhat foolishly, I accepted that challenge in 2020, wrote the initial DRA KEP (now known as “classic DRA”) and implemented most of it, then started over with a second KEP for today’s "structured parameters DRA". Initially, it was an uphill battle to convince maintainers that this work was necessary. It was only around 2023 that interest in DRA picked up, leading to the formation of the working group.

**John Belamaric:** I am a Senior Staff SWE at Google, and the third co-chair of WG Device Management, also since its inception. I am also a co-chair of [SIG Architecture](https://www.kubernetes.dev/community/community-groups/sigs/architecture/) since 2019. As Patrick mentioned, in late 2023, interest in DRA really picked up. The initial implementation, made autoscaling very challenging, and so there was some concern in the community about advancing it to beta. I got involved to try to help address some of those concerns, and the three of us, along with Tim Hockin, worked hard over the next few months to build a consensus around a new design. To facilitate this collaboration, we formed the working group after discussion at KubeCon in Paris in 2024.

## The problem and the solution

The working group emerged from a fundamental rethink of how Kubernetes interacts with specialized hardware. At the heart of this evolution is **Dynamic Resource Allocation (DRA)**. Rather than treating devices as simple integers, DRA provides a structured framework that breaks device management into four distinct stages:

- **Modeling:** Vendors use the **ResourceSlice API** to advertise the granular capabilities and capacity of their hardware.

[... middle omitted — see footer ...]


We welcome contributors at all levels – whether you're interested in the API design, the scheduler internals, driver development, or documentation. Come say hello.

## Summary

As Kubernetes evolves to support the AI/ML revolution and high-performance computing, the work happening within WG Device Management is becoming the foundation for how modern workloads are scheduled and operated at scale.

From the graduation of Dynamic Resource Allocation (DRA) to the next frontiers of health monitoring and topology-aware scheduling, this group is effectively rewriting the "handshake" between software and hardware.

If you’re interested in shaping the future of hardware-aware orchestration, now is the perfect time to get involved. Whether you want to help refine the API, build out drivers, or improve documentation, the working group welcomes all levels of experience and perspectives from across the community.

This is a mirror of the [original article](https://www.kubernetes.dev/blog/2026/06/24/wg-device-management-spotlight-2026).

- [←Previous](https://kubernetes.io/blog/2026/06/15/sig-storage-spotlight-2026/)
- [Next→](https://kubernetes.io/blog/2026/06/25/headlamp-knative-plugin/)

Last modified July 27, 2026 at 8:54 PM PST: [Repoint DRA links after docs reorganization (b4811b23fd)](https://github.com/kubernetes/website/commit/b4811b23fdc1a199b0d9754edf90579aa93b45de)

──────── [TRUNCATED] ────────
Showing 4,432 chars (head) + 1,386 chars (tail) of 24,314 total clean characters.
Full text saved to: /home/jana/.hermes/cache/web/kubernetes.io-1924dfdef8.md
To read the omitted middle: read_file path="/home/jana/.hermes/cache/web/kubernetes.io-1924dfdef8.md" offset=30 limit=200  (the file is the complete page; raise/lower offset to page through it).
─────────────────────────────
