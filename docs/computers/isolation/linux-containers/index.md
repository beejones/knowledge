---
title: "Linux Container Technologies"
description: "A guide to Linux-native container approaches, including LXC, LXD, Incus, Podman, and systemd-nspawn."
tags:
  - linux
  - containers
  - lxc
  - podman
  - isolation
---

# Linux Container Technologies

Linux provides kernel features used by many container systems. Different tools package those features into different workflows. Some focus on **application containers** (one application or service with its dependencies); others focus on **system containers** (an environment that resembles a lightweight Linux machine with multiple services and system processes).

![Comparison of common Linux container tools by their typical role and abstraction layer.](images/linux-container-landscape.svg)

## The shared Linux foundation

Linux container tools commonly rely on namespaces, cgroups, filesystem mounts, capabilities, seccomp, and security modules such as AppArmor or SELinux. The tools differ in how they create root filesystems, configure networks, manage lifecycle, and expose an interface to users.

## LXC

**LXC (Linux Containers)** is a low-level userspace interface for creating and managing system containers. It exposes Linux kernel isolation features and aims to provide an environment closer to a lightweight Linux machine than a single-process application container.

LXC supports unprivileged containers using user namespaces and UID/GID mappings. Prefer unprivileged containers for workloads that do not need host-level privileges. Privileged containers map container root to host root and should not be treated as a strong security boundary against an untrusted container administrator.

## LXD and Incus

**LXD** is a system-container and VM manager built around LXC technology. It provides a higher-level API, image management, profiles, storage, networking, and lifecycle operations.

**Incus** is an independent community-led system-container and VM manager that emerged from the LXD project. Both projects target system containers and virtual machines, but they are distinct projects with separate development and release processes. Check each project's current documentation before choosing one for a new deployment.

## Podman

**Podman** is a daemonless container engine with a command-line interface familiar to Docker users. It can manage containers, images, pods, volumes, and networks, and it supports rootless operation. Podman uses OCI-compatible images and delegates low-level container creation to OCI runtimes such as `crun` or `runc`.

Podman is often selected when daemonless operation, rootless workflows, or close integration with Linux system services is desirable. Its command syntax is similar to Docker, but configuration, networking, storage, and service-management details can differ.

## systemd-nspawn

**systemd-nspawn** runs a command or a Linux operating-system tree inside a lightweight namespace container. It is useful for creating isolated system environments and testing distributions or services. It is integrated with the systemd ecosystem, but it is not a drop-in replacement for Docker or a full container orchestration platform.

## Quick comparison

| Technology | Typical focus | Management style | Notes |
|---|---|---|---|
| LXC | System containers | Low-level tools and configuration | Direct interface to Linux container features |
| LXD | System containers and VMs | API and CLI manager | Higher-level lifecycle, image, network, and storage management |
| Incus | System containers and VMs | API and CLI manager | Community-led continuation in the LXD ecosystem; separate project |
| Podman | Application containers and pods | Daemonless CLI/API | Rootless workflows and OCI compatibility |
| systemd-nspawn | Lightweight system environments | systemd tools | Convenient for isolated OS trees and test environments |
| Docker Engine | Application containers | Client, daemon, API | See the dedicated [Docker page](../containers/docker/index.md) |

These categories describe typical use, not hard technical limits. Several tools can run similar OCI images or provide overlapping capabilities.

## Choosing an approach

- Choose **Podman or Docker** for application-focused workflows, image builds, and service containers.
- Consider **LXC with LXD or Incus** when you want long-lived system containers that behave more like small Linux machines.
- Consider **systemd-nspawn** for lightweight system-tree isolation that fits naturally into a systemd-based host.
- Choose a **VM such as Hyper-V** when you need a separate guest kernel or a stronger hardware-virtualization boundary.

For general concepts, start with [Containers: the Fundamentals](../containers/index.md). For full virtual machines, see [Hyper-V](../hyper-v/index.md).

## Sources and further reading

- [Linux Containers: LXC](https://linuxcontainers.org/lxc/)
- [LXC security and unprivileged containers](https://linuxcontainers.org/lxc/security/)
- [Canonical: LXD documentation](https://canonical.com/lxd/docs/latest/)
- [Incus documentation](https://linuxcontainers.org/incus/docs/main/)
- [Podman documentation](https://docs.podman.io/en/stable/)
- [systemd-nspawn manual](https://www.freedesktop.org/software/systemd/man/latest/systemd-nspawn.html)
- [Linux kernel: Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)
