---
title: "Computer Isolation and Virtualization"
description: "An introduction to containers, Linux isolation technologies, Docker, and Hyper-V virtual machines."
tags:
  - isolation
  - virtualization
  - containers
  - hyper-v
---

# Computer Isolation and Virtualization

Isolation separates workloads so that one application, process, or operating system has limited visibility into and control over another. The mechanisms range from process-level boundaries to full hardware-assisted virtual machines.

## Topics

<div class="grid cards" markdown>

-   [**Android isolation**](android/index.md)

    Understand Android's per-app sandbox, why it differs from OCI containers, and how AVF provides protected virtual machines.

-   [**Containers**](containers/index.md)

    Understand container images, isolated processes, runtimes, and the role of containerd.

-   [**Docker**](containers/docker/index.md)

    Learn how Docker packages, builds, runs, and manages containerized applications.

-   [**Hyper-V**](hyper-v/index.md)

    Explore Microsoft's hypervisor and how it isolates complete virtual machines.

-   [**Linux container technologies**](linux-containers/index.md)

    Compare LXC, LXD/Incus, Podman, and systemd-nspawn.

</div>

## Choosing an isolation boundary

Containers normally isolate processes while sharing the host kernel. Virtual machines virtualize hardware and run a guest operating system with its own kernel. They solve related but different problems, and are often combined: a VM provides a machine boundary while containers organise applications inside it.

See [Containers](containers/index.md) for the fundamentals and [Hyper-V](hyper-v/index.md) for hardware virtualization.
