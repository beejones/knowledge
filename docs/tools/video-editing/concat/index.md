---
title: Concat — open-source video editor and CapCut alternative
description: A local-first cross-platform video editor with AI-assisted editing, a native Rust engine, and MCP/JSON-RPC automation.
tags:
  - concat
  - video-editing
  - open-source-software
  - capcut-alternative
  - nonlinear-editing
  - local-first
  - ai-video-tools
  - model-context-protocol
  - video-automation
  - rust
---

# Concat: an open-source alternative to CapCut

**Concat** is a free, open-source video editor for Windows, macOS, Linux and Android. The project describes itself as an open-source CapCut alternative. It is an independent project: it is not made by, endorsed by or affiliated with CapCut or ByteDance.

Its main appeal is the combination of a capable timeline editor, local AI-assisted production features, a local-first workflow and interfaces that allow scripts or AI agents to operate the editor.

[Project repository on GitHub](https://github.com/jub0t/Concat) · [Official website and downloads](https://concatapp.com/)

![Overview of Concat's local video-editing workflow, from media import through the timeline and AI-assisted tools to export.](images/concat-workflow.svg)

## What can Concat do?

Concat covers both conventional editing and common creator workflows:

- **Timeline editing:** split, trim, ripple-edit, merge and arrange clips across multiple tracks and timelines. It supports titles, images, shapes, blend modes, cropping and keyframes.
- **Transcript-based editing:** transcribe speech and edit the video by editing the transcript. Removing words, pauses or filler words can remove the corresponding parts of the recording.
- **Short-form video:** find candidate moments in a longer recording and turn them into vertical clips for formats such as YouTube Shorts, TikTok and Instagram Reels.
- **Captions:** generate word-level captions, style them, and import or export SRT subtitles.
- **Audio and voice:** text-to-speech, voice cloning, voice isolation, voiceover recording, denoising and loudness adjustment.
- **Visual effects:** background removal, green-screen support, masks, stabilisation, enhancement, transitions, filters, animations and speed ramps.
- **Export:** the project README describes export up to 4K at 60 fps, including H.264, HEVC and AV1, with 10-bit and transparent-video options.

Feature availability and performance can vary by operating system, hardware, model and release. Check the current release notes and system requirements before relying on a particular capability.

## How the AI features fit into the workflow

The project emphasises local processing. Its README says AI models for features such as captions, voices and background cut-out are downloaded once and can then work offline. The editor's core workflow is designed to keep source footage on the user's own device rather than requiring it to be uploaded to a cloud editing service.

That is useful when working with private recordings, interviews, family videos, internal training material or client footage. Local processing does not remove every privacy consideration: model downloads and application updates still require network access, and users should consult the project's current privacy policy for details of any optional online services.

![AI-assisted video workflow showing transcription, text-based editing, captions, voice and background processing, followed by timeline review.](images/concat-ai-workflow.svg)

Examples of useful workflows include:

1. Import an interview or presentation recording.
2. Generate a transcript and remove pauses or unwanted spoken sections by editing the text.
3. Create captions and correct their wording and timing.
4. Produce shorter vertical edits from selected moments.
5. Improve audio, isolate a voice or add a voiceover.
6. Add titles, effects and keyframes, then review and export the final video.

Voice cloning should only be used with appropriate consent and rights to the voice being reproduced. Likewise, users remain responsible for rights to footage, music, images and other material in their projects.

## A distinctive feature: automation for AI agents

Concat is not only a graphical editor. It also exposes editing operations to external software through a JSON-RPC API and a built-in **Model Context Protocol (MCP)** server. This lets a compatible AI agent or script create projects, import media, inspect a timeline, add or move clips, create titles and captions, set keyframes, apply effects and start exports.

The repository's MCP guide documents starting the server with `concat --mcp`. A compatible MCP client can then connect to the Concat process. The API and MCP tools are based on the same editing operations as the application.

![Architecture showing an AI agent connecting through MCP or JSON-RPC to Concat's editing engine and project files.](images/concat-agent-integration.svg)

This opens up workflows such as:

- Ask an agent to assemble a first cut from a folder of clips.
- Generate a rough podcast edit from a transcript.
- Create captioned vertical versions of a long video.
- Apply repeatable title, intro and outro templates.
- Automate batch exports or integrate editing into a larger content pipeline.

### Important MCP boundary

The agent can make real changes and create exports; MCP is not merely a read-only assistant. The current MCP documentation describes a window-connected mode and a headless mode, project-folder locking, and restrictions on where files may be written. Review those settings, keep the agent's allowed folders narrow, and inspect edits before publishing or overwriting important work. Do not give an agent access to sensitive media or directories it does not need.

## Concat compared with CapCut

Concat targets many of the same creator use cases as CapCut: short-form videos, captions, effects, voice tools and quick social-media edits. Its differentiators are its open-source code, local-first design, offline-capable AI features after model download, cross-platform support and its automation interfaces.

| Consideration | Concat | CapCut |
|---|---|---|
| Project model | Independent open-source editor | Proprietary commercial editor |
| Processing approach | Emphasises local editing and local AI models | Product features and processing depend on platform and feature |
| AI-agent integration | Built-in MCP server and JSON-RPC API | No equivalent built-in Concat-style MCP interface is claimed here |
| Platforms | Windows, macOS, Linux and Android, according to the project | Platform availability varies by CapCut product and region |
| Licence | AGPL-3.0-or-later, with additional licensing terms | Proprietary terms |

This is not a claim that the two products are identical or feature-for-feature interchangeable. Editing ergonomics, effects libraries, templates, mobile workflows and performance should be evaluated with your own footage and hardware.

## Architecture and technology

The project describes a native Rust engine with a GPU compositor. FFmpeg is an important media dependency; the documented source-build requirements include Rust 1.93 or newer, FFmpeg 7 or newer development libraries, CMake and a C++ compiler. These are build-from-source requirements, not prerequisites for every prebuilt installer.

The same underlying editing engine is exposed to the desktop interface and automation interfaces. This shared operation model is valuable: an AI agent can manipulate projects using the editor's own editing concepts rather than generating an unrelated video file from scratch.

## Availability and licensing

- **Platforms:** Windows, macOS, Linux and Android are listed by the project. Build, packaging and feature parity can vary by platform.
- **Cost:** the project describes the editor as free, with no watermark, account requirement or subscription for the official downloads.
- **Source licence:** AGPL-3.0-or-later. The repository also publishes additional licence terms for particular commercial use cases. Read the current [licensing documents](https://github.com/jub0t/Concat/tree/main) before redistributing, embedding or using the code in a commercial product.
- **Downloads:** use the [official Concat website](https://concatapp.com/) or the project's [GitHub Releases](https://github.com/jub0t/Concat/releases).

## Who might find it useful?

Concat is worth evaluating if you make YouTube videos, Shorts, Reels, tutorials, screen recordings, podcast clips or other social content and want an editor that combines a timeline with transcription and other local AI tools. Its MCP and JSON-RPC interfaces also make it especially interesting to developers experimenting with AI-assisted creative workflows.

For professional production, test the exact codecs, colour workflow, media formats, GPU performance, platform support and collaboration needs you depend on. An open-source alternative can be compelling without necessarily replacing every workflow you currently use in CapCut or another nonlinear editor.

## Sources and further reading

- [Concat — GitHub repository and README](https://github.com/jub0t/Concat)
- [Concat — MCP documentation](https://github.com/jub0t/Concat/blob/main/docs/MCP.md)
- [Concat — official website and downloads](https://concatapp.com/)
- [Concat — releases](https://github.com/jub0t/Concat/releases)
- [Concat — licensing information](https://github.com/jub0t/Concat/blob/main/LICENSING.md)

---

*Product capabilities and licence details can change. This page summarises the upstream project and should be checked against its current documentation before making deployment or licensing decisions.*
