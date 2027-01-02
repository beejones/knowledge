---
title: "Containers: the Fundamentals"
description: "How containers package applications, isolate processes, and use runtimes such as containerd."
tags:
  - containers
  - containerd
  - virtualization
  - isolation
---

# Containers: the Fundamentals

A **container** is an isolated environment for one or more processes. It packages an application with the files, libraries, runtime, and configuration it needs, while relying on the host operating-system kernel for core services. Unlike a conventional virtual machine, a Linux container does not normally boot a separate guest kernel.

![Conceptual layout of containers sharing a host kernel while retaining separate process and filesystem views.](images/container-host-kernel.svg)

## Images and containers

A **container image** is a versioned, mostly immutable template containing an application and its runtime dependencies. It is commonly stored as a set of content-addressed layers. A **container** is a created or running instance based on an image, with its own runtime configuration and usually a writable layer.

Images are designed to be reused. Several containers can be created from the same image without each needing a separate copy of every read-only layer. Data that must survive replacement of a container should be stored in a volume or another persistent service, not only in the container's writable layer.

## How isolation works on Linux

Linux containers are assembled from kernel mechanisms rather than from one single “container feature”:

- **Namespaces** give processes separate views of selected resources, such as process IDs, mount points, network interfaces, hostnames, IPC objects, and user IDs.
- **Control groups (cgroups)** account for and limit resource use, including CPU, memory, and I/O.
- **Capabilities** divide traditional root privileges into smaller permissions.
- **Seccomp** can restrict which system calls a process may make.
- **Linux Security Modules**, such as AppArmor and SELinux, can apply additional mandatory access controls.
- **Filesystem layers and mounts** provide the container's root filesystem and writable storage.

These controls work together. Namespaces provide separation of views; cgroups manage resource accounting and limits; security policies reduce the actions available to processes.

## The container runtime stack

The word *runtime* is used for more than one layer. A simplified Linux stack looks like this:

![Simplified container stack from an operator or orchestrator request to the Linux kernel.](images/container-runtime-stack.svg)

1. A user-facing tool or orchestrator requests that a workload be created.
2. A higher-level manager such as **containerd** manages image transfer, content storage, snapshots, metadata, and the container lifecycle.
3. A low-level OCI runtime, commonly **runc** or **crun**, configures the process and asks the kernel to start it with the requested isolation settings.
4. The Linux kernel enforces namespaces, cgroups, capabilities, system-call filters, and other controls.

**containerd** (spelled with a final “d”) is an industry-standard container runtime daemon and lifecycle manager. It is not the same thing as Docker, and it does not itself provide the entire developer workflow. It can be used by Docker Engine and by Kubernetes integrations through the Container Runtime Interface (CRI). Its responsibilities include image and content management, snapshots, and coordinating the execution lifecycle through lower-level runtimes.

## Containers versus virtual machines

| Characteristic | Container | Virtual machine |
|---|---|---|
| Isolation boundary | Process and kernel features | Hypervisor and virtual hardware |
| Kernel | Normally shared with host | Guest has its own kernel |
| Startup | Usually fast; starts processes | Boots a guest operating system |
| Footprint | Often smaller | Usually larger because of guest OS |
| Workload compatibility | Must be compatible with the host kernel/OS container model | Can run a different supported guest OS |
| Typical use | Application packaging, services, build jobs | Stronger workload separation, different OSes, legacy systems |

Containers are not simply “lightweight VMs”. Sharing a kernel changes both the performance model and the security boundary. A kernel vulnerability or overly broad container configuration can affect the host. For higher-risk workloads, combine containers with additional isolation, such as a VM, a hardened runtime, or a dedicated host.

On Windows and macOS, many tools run Linux containers inside a managed Linux virtual machine because those containers require a Linux kernel. Android also uses Linux kernel security mechanisms, but its app sandbox is not an OCI container runtime; see [Android application isolation](../android/index.md) for the distinction. Windows also supports Windows containers, which use Windows-specific isolation and compatibility rules.

## Security and operational practices

- Prefer rootless or unprivileged execution where practical.
- Avoid privileged containers and avoid mounting the host root filesystem or the container runtime socket into workloads unless absolutely necessary.
- Drop unnecessary Linux capabilities and use seccomp and AppArmor/SELinux policies.
- Set CPU, memory, process, and I/O limits.
- Keep host kernels, runtimes, and images patched; scan images and use trusted registries.
- Treat secrets separately from image layers and container environment defaults.
- Use read-only filesystems where possible and persist important data outside replaceable containers.
- Remember that a container is not a security boundary equivalent to a separate physical machine in every threat model.

## Where to go next

- [Docker](docker/index.md) explains the developer platform and how Docker Engine uses containerd.
- [Linux container technologies](../linux-containers/index.md) compares LXC, LXD/Incus, Podman, and systemd-nspawn.
- [Hyper-V](../hyper-v/index.md) explains full virtual machines and how containers can run inside them.

## Sources and further reading

- [Docker: What is a container?](https://docs.docker.com/learn/content/what-is-a-container/)
- [containerd documentation](https://containerd.io/docs/)
- [containerd Runtime V2 architecture](https://containerd.io/docs/main/runtime-v2/)
- [Linux kernel: Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)
