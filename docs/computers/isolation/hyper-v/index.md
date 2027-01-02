---
title: "Hyper-V: Microsoft's Hypervisor"
description: "An introduction to Hyper-V architecture, virtual machines, isolation, networking, and common use cases."
tags:
  - hyper-v
  - virtualization
  - windows
  - isolation
---

# Hyper-V: Microsoft's Hypervisor

**Hyper-V** is Microsoft's hardware-virtualization platform for creating and running virtual machines (VMs) on supported Windows systems. A hypervisor provides an abstraction of processor, memory, storage, and network devices so that multiple guest operating systems can run on one physical computer.

![Simplified Hyper-V layout with the hypervisor, root partition, and isolated child partitions.](images/hyper-v-architecture.svg)

## How Hyper-V is organised

Hyper-V uses a hypervisor-based architecture with partitions:

- The **hypervisor** provides the low-level isolation and virtualization layer.
- The **root partition** runs the Windows management stack and has direct access to physical hardware. It creates and manages child partitions.
- **Child partitions** host guest operating systems. Each guest sees virtual processors, memory, and devices rather than directly controlling the host hardware.
- **VMBus** provides an efficient communication path between virtualized devices and services. Virtualization Service Providers (VSPs) in the root partition communicate with Virtualization Service Clients (VSCs) in guest partitions.

Hyper-V is commonly described as a type-1 hypervisor: the hypervisor layer runs directly on the hardware, while Windows provides the management environment in the root partition.

## Virtual machines and containers

A Hyper-V VM runs a guest operating system with its own kernel. A container normally isolates processes while sharing the host kernel. This makes VMs useful when you need a separate operating-system environment, a different supported guest OS, or a stronger boundary between workloads. Containers are often more convenient for packaging and scaling application processes.

The two approaches can be combined: run a Linux VM under Hyper-V and run multiple Linux containers inside that VM. This is also broadly how many desktop container environments provide Linux containers on Windows.

## Common uses

- Run Linux or another supported guest OS on a Windows host.
- Build repeatable development and test environments.
- Isolate legacy applications or services.
- Consolidate server workloads.
- Create disposable test machines and snapshots/checkpoints for controlled testing.
- Host container workloads inside a VM where an additional virtualization boundary is useful.

## Operational considerations

Hyper-V requires compatible hardware virtualization support and appropriate firmware settings. VM performance depends on CPU and memory allocation, storage performance, virtual networking, and guest integration. A VM still needs patching, identity controls, backups, and monitoring; virtualization does not remove normal operating-system security responsibilities.

Hyper-V isolation is not a substitute for secure configuration. Keep the host and guests updated, restrict management access, use checkpoints appropriately (not as a backup strategy), and protect virtual disks and saved-state files.

## Where containers fit

See [Containers: the Fundamentals](../containers/index.md) to understand process-level isolation, images, and containerd. For a comparison of Linux-native container approaches, see [Linux container technologies](../linux-containers/index.md).

## Sources and further reading

- [Microsoft Learn: Hyper-V overview](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview)
- [Microsoft Learn: Hyper-V architecture](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/architecture)
