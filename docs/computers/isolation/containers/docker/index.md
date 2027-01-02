---
title: "Docker: Building and Running Containers"
description: "How Docker Engine, images, Dockerfiles, volumes, networks, and containerd fit together."
tags:
  - docker
  - containers
  - containerd
  - devops
---

# Docker: Building and Running Containers

[Docker](https://www.docker.com/) is a platform and toolchain for building, distributing, and running containerized applications. It makes container workflows accessible through a command-line interface, APIs, image-building tools, registries, networking, and persistent storage.

This page assumes the basic concepts introduced in [Containers: the Fundamentals](../index.md). Docker is one way to build and manage containers; it is not the definition of container technology itself.

![Docker client, daemon, containerd, OCI runtime, and Linux kernel responsibilities.](images/docker-architecture.svg)

## Docker Engine architecture

A typical Docker Engine installation uses a client-server model:

- **Docker CLI (`docker`)**: the command-line client used by people and scripts.
- **Docker daemon (`dockerd`)**: accepts API requests and manages Docker objects such as images, containers, networks, and volumes.
- **containerd**: handles core container lifecycle and image-related responsibilities delegated by Docker Engine.
- **OCI runtime (commonly `runc`)**: creates and starts the isolated process using kernel features.
- **Operating-system kernel**: enforces the actual process, filesystem, network, and resource boundaries.

The exact internal integration can evolve across Docker releases, but the important distinction remains: Docker provides a user-facing engine and workflow; containerd is a lower-level component used to manage container lifecycle; an OCI runtime performs the final setup to launch the container process.

## Images, Dockerfiles, and containers

A Docker image is a reusable template. A **Dockerfile** describes how to build it, usually as a sequence of instructions such as choosing a base image, copying application files, installing dependencies, and setting the default command.

A container is created from an image. It can be started, stopped, inspected, replaced, and connected to other containers. Rebuilding an image produces a new image rather than modifying the original image in place.

Example Dockerfile:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

This is an illustrative starting point. Production images should use trusted, preferably pinned base-image versions, avoid embedding secrets, run as a non-root user where possible, and include only the dependencies needed at runtime.

## A basic command sequence

```bash
# Download an image
 docker pull nginx:stable

# Start a container and publish its HTTP port
 docker run --name web --detach --publish 8080:80 nginx:stable

# Inspect the running container
 docker ps
 docker logs web

# Stop and remove it
 docker stop web
 docker rm web
```

The example publishes host port `8080` to container port `80`. A published port makes the service reachable through the host's network interfaces subject to host firewall and Docker networking configuration. Do not expose administrative or sensitive services publicly by default.

## Volumes and networks

A container's writable layer is normally disposable. Use **volumes** for data that must outlive a container, such as database files. Use **networks** to control how containers communicate and to separate application tiers. A common application may have a web container, an application container, and a database container on a private network, with only the web service publishing a host port.

## Docker Desktop and operating systems

On Linux, Docker Engine can use the host Linux kernel directly. On macOS and Windows, Docker Desktop commonly runs Linux containers inside a managed Linux VM because the host kernel is not Linux. Windows containers are a separate option on supported Windows systems and use Windows container isolation modes.

## Docker and containerd

Docker Engine and containerd are related but distinct projects. Docker's daemon handles the Docker API and higher-level objects; it delegates core lifecycle work to containerd, which coordinates lower-level runtimes. containerd can also be used independently by other platforms, so learning the containerd layer helps explain container systems beyond Docker.

For the foundational concepts, see [Containers: the Fundamentals](../index.md). For alternatives and Linux-native tools, see [Linux container technologies](../../linux-containers/index.md).

## Sources and further reading

- [Docker Engine documentation](https://docs.docker.com/engine/)
- [Docker: What is a container?](https://docs.docker.com/learn/content/what-is-a-container/)
- [Docker: containerd vs. Docker](https://www.docker.com/blog/containerd-vs-docker/)
- [containerd documentation](https://containerd.io/docs/)
