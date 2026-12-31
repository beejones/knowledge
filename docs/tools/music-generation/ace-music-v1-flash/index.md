---
title: "ACE Music v1 Flash: local AI music generation"
description: "An overview of ACE Music v1 Flash, its looped language model, music-token and audio-generation pipeline, local inference options, creative workflows and model licence."
tags:
  - ace-music
  - music-generation
  - text-to-music
  - ai-music
  - open-weight-models
  - local-inference
  - music-production
  - audio-ai
---

# ACE Music v1 Flash: local AI music generation

**ACE Music v1 Flash** is a music-generation model and application from the ACE-Music project. It is designed to generate complete songs from a text description and optional lyrics, with inference intended to run locally on a user's computer. The project combines a compact, recurrent language model with a diffusion transformer and an audio decoder, and streams audio as generation proceeds.

- [GitHub repository](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- [Official ACE Music website](https://acemusic.ai/)
- [Project documentation](https://ace-music.github.io/)

![ACE Music v1 Flash pipeline, from a prompt and optional lyrics through planning, music tokens, diffusion and audio decoding.](images/ace-music-generation-pipeline.svg)

## What can it do?

The project describes Flash as a system for generating a whole song from one prompt. Its current README advertises songs up to ten minutes, 48 kHz stereo output, vocal songs in around 30 languages or instrumental music, and the option to provide lyrics. Those are upstream project specifications; actual duration, quality and speed depend on the selected model configuration and hardware.

Its main workflows include:

- **Prompt-to-song:** describe genre, mood, instrumentation, vocal style and arrangement; optionally provide lyrics.
- **Musical planning:** inspect or edit plan information such as language, tempo, key, meter and duration.
- **ABC notation:** optionally generate a readable score for melody and harmony before rendering audio. The project says Flash can follow edits to the score, for example transposing it or changing the vocal register.
- **Revision:** retake the ending, replace a time range, or remix a song with a new style or tempo rather than always starting over.
- **Export:** save generated audio in formats including FLAC, MP3, WAV, AAC, Opus and Ogg Vorbis.
- **Studio workflows:** use optional audio models for tasks such as stem separation, and additional models for speech or sound effects in the same desktop workspace.

The desktop application also describes a multitrack editor, song artwork and music-video workflows. These are capabilities of the broader ACE Music application and its optional models, not all functions of the Flash music-generation weights alone.

## How the generation pipeline works

The project's technical documentation describes three main stages, with a separate draft model helping the language-model stage run faster:

1. **Plan and tokenise the musical idea.** A language model based on Qwen3.5 2B, modified into a looped transformer, interprets the description and optional lyrics. It writes a structured plan, may produce an editable ABC score, and then generates a stream of music tokens. The project documents a rate of 25 music tokens per second.
2. **Drafting assistance.** DSpark proposes groups of candidate tokens. The main language model verifies the proposals, retaining candidates according to its own sampling process. This speculative-decoding approach aims to speed up generation without simply accepting unchecked draft output.
3. **Render audio.** A 2B diffusion transformer (DiT) converts the music-token representation, together with conditioning information such as the description and lyrics, into an audio latent representation. A convolutional audio decoder converts that representation into 48 kHz stereo audio.


### Why use a looped transformer?

The language model is based on Qwen3.5 2B. The upstream project describes using its 24 layers in a prelude–recurrent-block–coda layout: eight prelude layers, eight recurrent layers that are run more than once, and eight coda layers. The default configuration runs the middle block twice per token; the same weights support one, two or three passes. Reusing the recurrent block is intended to give the model additional processing depth without storing a completely separate larger stack of weights.

This is the architectural idea behind the project's phrase **“Loop Is All You Need.”** It is a model-design choice, not a guarantee that every prompt or musical style will be handled equally well.

![Schematic of the prelude, repeated recurrent block and coda in the looped language model.](images/ace-music-looped-transformer.svg)

### Streaming rather than waiting for the entire song

The system does not need to finish writing all music tokens before producing the first audio. The DiT renders overlapping windows as enough tokens become available; the first window can be generated while the language model is still composing later parts. This is why the project emphasises hearing the song while it is being written. The exact start time and real-time factor vary by backend, precision and machine.

## Running locally and supported hardware

ACE Music v1 Flash is designed for local inference, but “runs locally” does not mean that every computer will run it equally well. The project documents several backends and hardware paths:

| Hardware / platform | Documented inference route |
|---|---|
| Apple silicon | MLX |
| NVIDIA GPU | vLLM for the language model, with PyTorch for the DiT and decoder; C++ is another option |
| AMD GPU | PyTorch with vLLM or a platform-specific runtime, depending on OS and setup |
| Other supported GPUs or CPU | C++ backend, with CPU or Vulkan where supported |
| Hygon DCU / Moore Threads | Specialised Linux environments documented by the project |

The install guide reports that an 8 GB GPU mode is available using staged execution, while a more comfortable setup may need more memory. It estimates about 13 GB of disk for the four model directories, in addition to the inference environment. Apple-silicon memory figures and GPU memory requirements are not directly interchangeable, so check the current installation guide for your exact device.

![Overview of ACE Music's local inference backends and hardware-specific execution paths.](images/ace-music-local-backends.svg)

The first installation downloads the application environment and model files. Once the relevant models are installed, local inference can run without sending each prompt and generated audio to a cloud music-generation service. Downloads, updates, optional online services and any explicitly configured external API use still involve network access.

## Ways to use it

ACE Music exposes several interfaces to the same underlying generation service:

- **Desktop / local web interface:** the application starts a local service; the project README documents its page at `http://127.0.0.1:23765`.
- **Command line:** useful for repeatable generations, batch workflows and scripts.
- **HTTP API:** lets another local application submit jobs and inspect results.
- **Agent skill:** the repository includes an `acemusic` skill so compatible coding or desktop agents can invoke the tool.

Example commands from the upstream README:

```bash
# Generate from a built-in example
acemusic run --example 009 -o duet.flac

# Generate from a description and a lyrics file
acemusic run "Warm, cinematic soul with piano and strings" \
  --lyrics-file lyrics.txt -o song.flac

# Remix a song into another style
acemusic remix SONG "deep house" --bpm 124

# Keep the beginning and regenerate from a later point
acemusic retake SONG --at 30

# Replace a short time range
acemusic replace SONG --from 28 --to 33

# Export an existing song
acemusic export SONG -o song.mp3
```

The exact command options can change; consult the upstream [command reference](https://ace-music.github.io/).

## Practical applications

ACE Music v1 Flash may be useful for:

- **Songwriting and arrangement sketches:** quickly explore genre, tempo, instrumentation, mood and vocal approaches.
- **Independent music production:** create draft tracks or starting points for later editing in a digital audio workstation (DAW).
- **Video and podcast production:** prototype background music, transitions or short musical themes, subject to rights and platform requirements.
- **Games and interactive media:** develop musical concepts or variations during prototyping; check the model licence before using it in a commercial product or hosted generation service.
- **Education and experimentation:** explore how text prompts, lyrics, musical plans, score representations and audio generation relate.
- **Agent-driven workflows:** call the CLI or HTTP interface from a script or supported agent to automate repeatable creative tasks.

It is best treated as a creative assistant and rapid ideation tool, not as a substitute for musical direction, arrangement review, mastering or rights clearance.

## Quality, benchmarks and limitations

The project publishes evaluations on WildSongBench and reports its own results for song quality, prompt adherence and generation speed. Its README currently reports a SongBench mean of 6.582 and Q3O prompt-adherence score of 4.791 on that benchmark. These are project-reported benchmark results, not an independent guarantee of subjective quality or a universal comparison across all music-generation systems. The repository provides prompts, seeds and scoring details for reproducing its evaluations.

Important limitations to keep in mind:

- Results vary with prompts, language, genre, lyrics, model depth, precision and inference backend.
- “Faster than real time” is a benchmark claim tied to tested hardware; it should not be assumed for every GPU or CPU.
- Generated vocals, lyrics and compositions still need human review for intelligibility, musical coherence and accidental similarity to existing works.
- Local generation reduces the need to upload private prompts and source material to a cloud generator, but does not itself solve copyright, consent, attribution or data-governance questions.
- Optional stem separation, image, speech and sound-effect models may have different licences and hardware requirements from Flash.

## Licensing: code and weights are different

This distinction is important. The **source code** in the GitHub repository is licensed under Apache License 2.0. The **ACE Music v1 Flash model weights and related model materials** are covered by a separate ACE Music v1 Flash Community License Agreement from TimeDomain, Inc. It is therefore inaccurate to assume that the model weights have the same unrestricted permissions as the Apache-licensed application code.

The community agreement permits some commercial use but includes conditions and restrictions. Among other things, it sets a notification and separate-licence process after annual revenue exceeds USD 500,000, and requires a separate written licence for offering the licensed model as a service whose main purpose is generating music or audio for others. It also restricts use for unauthorised imitation of identifiable artists' voices or likenesses, certain harmful or unlawful uses, and using the model or its outputs to train or improve other AI models (with specified exceptions). The agreement also requires attribution in certain products and services.

Read the current [Community License Agreement](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE) before commercial deployment, redistribution, hosting, model modification or integrating the weights into another product. Optional models and third-party components have their own terms. This summary is informational, not legal advice.

## Getting started and project links

- [GitHub repository and README](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- [Installation and hardware guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md)
- [How the model works](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/HOW_IT_WORKS.md)
- [Command-line reference and application documentation](https://ace-music.github.io/)
- [Model weights and model card](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)
- [Community License Agreement](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE)
- [ACE Music website](https://acemusic.ai/)

*Reviewed against the upstream repository and documentation on 31 December 2026. Features, hardware support, benchmark results and licence terms may change; verify the current upstream documentation before installing or using the model.*
