---
title: Git Large File Storage (Git LFS)
tags:
  - git
  - git-lfs
  - version-control
  - large-files
  - binary-files
  - software-development
  - source-code-management
---
# Git Large File Storage (Git LFS)

Git Large File Storage (Git LFS) is an extension to Git for versioning large binary files—such as audio, video, datasets and machine-learning model files—without placing every full binary version directly in the ordinary Git object database.

Git LFS is an educationally useful concept even when a repository does not currently need it. This page explains the mechanism; it does **not** recommend enabling LFS for this Knowledge Base or changing its current repository configuration.

## Why ordinary Git can struggle with large binaries

Git is particularly efficient with text files because it can show line-based differences and compress repository objects. Many binary formats do not have meaningful line-based diffs. A small edit to a large video or model can therefore result in another large version being stored in Git history.

That can make clones, fetches, backups and repository storage increasingly expensive. Deleting a large file from the latest commit does not remove its earlier versions from Git history.

## The central idea: pointer in Git, content in LFS storage

When a path is tracked by Git LFS, Git stores a small text pointer in the repository instead of the large file contents. The actual content is stored by an LFS server and identified by a cryptographic SHA-256 object ID and its size.

![Git and LFS storage relationship](images/git-lfs-architecture.svg)

A typical pointer looks like this:

```text
version https://git-lfs.github.com/spec/v1
oid sha256:4cac19622fc3ada9c0fdead...
size 84977953
```

The hash and size above are illustrative. The pointer is not the file itself: it is a reference that allows the LFS client to retrieve and verify the corresponding object.

## What happens during add, commit, push and checkout?

Git LFS integrates with Git through clean and smudge filters (or their newer equivalent process filters):

1. **Track:** a `.gitattributes` rule identifies file patterns that should use LFS.
2. **Add:** when a matching file is staged, the LFS clean filter uploads or prepares the content and places a pointer in Git's index.
3. **Commit:** Git commits the small pointer like any other file.
4. **Push:** Git sends normal Git objects, while the LFS client transfers the large objects to the LFS server.
5. **Checkout / clone:** the LFS client reads pointers and downloads the matching content, replacing pointers in the working tree with the real files.

![Git LFS file lifecycle](images/git-lfs-lifecycle.svg)

The normal Git commands remain familiar, but the LFS client must be installed and able to reach the configured LFS server for the real content to be available.

## What kinds of files might use Git LFS?

| Domain | Examples | Why LFS may help |
|---|---|---|
| Video and audio | MP4, MOV, WAV, FLAC | Large files; binary changes are not line-diff friendly |
| Design | PSD, large TIFF, some 3D assets | Large binary source assets |
| Machine learning | Model weights, checkpoints, some datasets | Often hundreds of MB or several GB |
| Game development | Textures, sound, binary asset bundles | Large assets shared by a team |
| Research | Experimental datasets and simulation outputs | Reproducible versioned inputs |

Not every binary file belongs in LFS. Small images, icons, PDFs and website assets may be simpler and more portable when stored directly in Git. Choose based on file size, change frequency, collaboration needs and hosting limits.

## Example: tracking selected file types

The following is an illustrative setup for a separate repository. It is **not** a command to run in the current Knowledge Base repository.

```bash
# Install Git LFS using your operating system's package manager,
# then initialise it for your user account:
git lfs install

# Track selected patterns in this repository:
git lfs track "*.psd"
git lfs track "*.wav"
git lfs track "*.mp4"
git lfs track "*.safetensors"

# Review and commit the generated attributes rules:
cat .gitattributes
git add .gitattributes
git add path/to/large-assets/
git commit -m "Track large assets with Git LFS"
git push
```

`git lfs track` writes rules to `.gitattributes`. Commit that file so collaborators know which paths use LFS. A collaborator generally installs Git LFS and runs `git lfs install` once on their machine. Existing large files already committed to ordinary Git history are not automatically migrated by adding a tracking rule; migration requires a deliberate history rewrite, such as `git lfs migrate`, and coordination with collaborators.

## Useful inspection and recovery commands

```bash
# Show LFS-tracked paths and patterns
git lfs track

# Show LFS objects known to the local repository
git lfs ls-files

# Fetch LFS objects for the current ref
git lfs fetch

# Populate the working tree from available LFS objects
git lfs checkout

# Check LFS configuration and connectivity
git lfs env
```

`git lfs fetch` downloads objects into local LFS storage; `git lfs checkout` places available content into the working tree. A normal `git pull` commonly invokes the configured LFS download process automatically, but exact behaviour depends on client configuration and environment.

## Benefits and trade-offs

### Benefits

- Keeps large binary contents out of ordinary Git history.
- Preserves Git-style versioning and collaboration workflows.
- Uses content hashes so an LFS object can be identified and verified.
- Lets a repository choose patterns rather than moving every binary file to LFS.

### Trade-offs

- Requires Git LFS client support and access to a compatible LFS server.
- LFS hosting commonly has separate storage and bandwidth quotas or billing.
- Cloning a repository may still download large files unless smudge/download behaviour is configured to defer them.
- Backups and mirrors must include the LFS objects, not just the Git repository.
- History migration can rewrite commit IDs and disrupt collaborators.
- Some hosting, deployment and static-site workflows do not serve LFS objects as ordinary website assets; check the host's current support before relying on LFS for published files.

![Git versus Git LFS conceptual comparison](images/git-vs-lfs.svg)

## Git LFS is not a general-purpose file server

LFS is designed to version large files associated with a Git repository. It is not a replacement for object storage, a media CDN, a dataset registry or a model hub. For very large datasets and model collections, dedicated artifact stores or model registries may provide better access controls, metadata, caching and lifecycle management.

## When should you use it?

Consider Git LFS when a team needs large binary files versioned alongside source code and the hosting provider's LFS quotas and workflows fit the project. Avoid it when files are small, generated, easily reproducible, or better handled by a dedicated artifact service.

For this Knowledge Base, the goal is to understand the concept. No `.gitattributes` rules, LFS migration or repository configuration changes are included in this article.

## Further reading

- [Git LFS project and documentation](https://git-lfs.com/)
- [Git LFS source repository](https://github.com/git-lfs/git-lfs)
- [GitHub: About Git Large File Storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
- [Git LFS specification](https://github.com/git-lfs/git-lfs/blob/main/docs/spec.md)
