---
title: "Android Application Isolation and Containers"
description: "How Android isolates apps, how that differs from Linux containers, and where containers and virtual machines fit on Android devices."
tags:
  - android
  - isolation
  - security
  - containers
  - virtualization
---

# Android Application Isolation and Containers

Android is built on the Linux kernel, but its normal application model is not the same as running Docker or another OCI container engine on a Linux server. Android already gives each application a kernel-enforced sandbox, then layers Android-specific security controls and framework services on top. It does not normally package every installed app as a Docker-style container.

This distinction matters: **Android uses Linux isolation mechanisms, but an Android app sandbox is not an OCI container.**

## How Android isolates applications

Android assigns each installed application a Linux user ID (UID) and runs its processes under that identity. The kernel uses ordinary Unix ownership and permissions to keep one app's private data separate from another app's data. Android adds several further controls:

- **SELinux** applies mandatory access-control policy to apps and system services. Android's policy is designed to deny access unless it is explicitly allowed.
- **seccomp-BPF** restricts the system calls available to application processes, reducing the kernel interface exposed to an app.
- **Linux capabilities and process credentials** limit privileged operations.
- **Android permissions** mediate access to protected resources and APIs, such as location, camera, microphone, and contacts.
- **Binder IPC** provides controlled inter-process communication through Android's framework and service architecture.

![Conceptual layers used to isolate an Android application from other apps and the operating system.](images/android-app-sandbox.svg)

The app sandbox is enforced by the kernel, not merely by a convention in the Android SDK. Root access, a compromised kernel, misconfigured device policy, or a vulnerability in a privileged component can weaken the boundary; the sandbox should not be treated as an absolute guarantee.

## Why Android apps are not normally Docker containers

The fact that Android uses the Linux kernel does not automatically make a phone a conventional Linux container host. A general-purpose OCI container engine needs more than a Linux kernel:

1. **A compatible kernel configuration.** Container runtimes rely on kernel features such as namespaces, cgroups, filesystem and mount operations, and security controls. Android devices vary in kernel versions, enabled features, and vendor configuration.
2. **Permission to configure isolation.** Creating namespaces, configuring networking, mounting filesystems, and managing cgroups can require privileges that ordinary Android apps do not have. Android deliberately restricts applications from acquiring broad host-level control.
3. **A suitable userspace and runtime stack.** A typical Docker deployment expects an OCI runtime, image and snapshot management, storage and network setup, and often a long-running daemon. Android uses its own init, service management, app lifecycle, package manager, and userspace libraries rather than the standard server-Linux environment many container setups assume.
4. **A different application model.** Android apps are installed as packages and integrated with the framework, lifecycle, permissions, graphics, and Binder services. Wrapping each app in an OCI image would duplicate or bypass much of that model without automatically improving its existing sandbox.
5. **Mobile resource and lifecycle constraints.** Phones aggressively manage background work, battery, memory, and thermal load. A permanently running container daemon and server-style workloads are not the default design target.

These are practical and policy constraints, not a claim that the Linux kernel is incapable of containers on every Android device. The available kernel features and permissions differ by device and Android build.

## Can containers run on Android at all?

Sometimes, with important qualifications:

- **Without root:** terminal environments such as Termux can provide a useful Linux-like command-line userspace. Tools such as `proot` can emulate aspects of a filesystem and process environment, but this is not equivalent to kernel-isolated OCI containers. A proot environment does not create the same security boundary as namespaces and cgroups.
- **With root and a suitable kernel:** advanced users may be able to run container tooling or Linux system environments, but support depends on kernel configuration, available capabilities, storage, networking, and the particular device. This is not a standard Android feature or a portable assumption.
- **On another machine:** an Android device can control a Docker or Podman host over SSH or an API. In that case the containers run on the remote Linux host, not inside Android.

For ordinary Android app development, use Android's native application sandbox and platform APIs. For a full Linux container workload, a Linux server, workstation, or Linux virtual machine is usually the more predictable host.

## Android Virtualization Framework and Microdroid

Android also has a separate technology for stronger isolation: the **Android Virtualization Framework (AVF)**. On supported devices, AVF can run protected virtual machines (pVMs). **Microdroid** is a small Android-derived operating system designed to run native workloads inside these virtual machines.

![Comparison of Android's normal app sandbox, a Linux OCI container, and an AVF protected virtual machine.](images/android-isolation-models.svg)

A pVM is a virtual-machine boundary, not a Docker container. It provides a separate guest environment and is intended for workloads that need stronger confidentiality and integrity guarantees than the ordinary Android app environment. AVF availability depends on device hardware, firmware, Android build, and system permissions; its framework APIs are restricted and are not generally available to arbitrary third-party apps.

## Android isolation compared with containers and VMs

| Model | Main boundary | Kernel | Typical purpose |
|---|---|---|---|
| Android app sandbox | App UID plus SELinux, seccomp, permissions, and framework controls | Shared Android kernel | Isolate installed mobile applications |
| Linux OCI container | Namespaces, cgroups, capabilities, seccomp, mounts, and security modules | Shared host Linux kernel | Package and isolate services or workloads |
| Virtual machine | Hypervisor and virtual hardware | Guest kernel | Run a separate operating system or create a stronger workload boundary |
| Android pVM / Microdroid | Hardware-assisted protected VM | Guest kernel/environment | Isolate selected sensitive workloads on supported Android devices |

These models overlap in the broad goal of isolation, but they are designed for different operating environments. Android's app sandbox is the normal mechanism for mobile apps; OCI containers are primarily a deployment and process-isolation model for compatible hosts; VMs provide a separate guest kernel.

## Related topics

- [Containers: the Fundamentals](../containers/index.md) explains OCI images, Linux namespaces, cgroups, and containerd.
- [Linux Container Technologies](../linux-containers/index.md) compares LXC, LXD/Incus, Podman, and systemd-nspawn.
- [Hyper-V](../hyper-v/index.md) introduces hardware virtualization on Windows.

## Sources and further reading

- [Android Open Source Project: Application Sandbox](https://source.android.com/docs/security/app-sandbox)
- [Android Open Source Project: SELinux in Android](https://source.android.com/docs/security/features/selinux)
- [Android Open Source Project: Cgroup abstraction layer](https://source.android.com/docs/core/perf/cgroups)
- [Android Open Source Project: Microdroid](https://source.android.com/docs/core/virtualization/microdroid)
- [Android Open Source Project: Android Virtualization Framework](https://source.android.com/docs/core/virtualization)
- [OCI Runtime Specification](https://github.com/opencontainers/runtime-spec)
