---
title: Licensing
description: Artifact-by-artifact licensing policy for ROS2X Research.
---

# Licensing

ROS2X Research is maintained by Gh0stlyKn1ght. Copyright in original
material here is held by Juan Carlos Nevarez unless a specific file
states otherwise. NEONSHELL Security Research Group is the research and
publishing brand associated with this work; unless a specific file
explicitly says otherwise, NEONSHELL is not the copyright owner.

| Purpose | Name |
| --- | --- |
| Legal copyright owner | Juan Carlos Nevarez |
| Author and lead researcher credit | Gh0stlyKn1ght |
| Research and publishing brand | NEONSHELL Security Research Group |

| Path | License | Notes |
| --- | --- | --- |
| `cases/*/README.md`, `reproduction.md`, `redaction.md`, `manifest.yaml`, `artifacts/` | [CC BY 4.0](LICENSE-CONTENT.md) | Write-ups and sanitized evidence, subject to the exceptions below. |
| Original tooling in `cases/*/artifacts/` named in its `NOTICE`, including scripts, build recipes and source diffs | [Apache License 2.0](LICENSE) | Consult the directory NOTICE for the file list and upstream credits. |
| `cases/CVE-2023-50257/artifacts/dispose-template.bin` | [Apache License 2.0](LICENSE) | Explicit data exception in the [case NOTICE](cases/CVE-2023-50257/artifacts/NOTICE). |
| `cases/*/harness/` (source code, Dockerfiles, build files) | [Apache License 2.0](LICENSE) | Original harness/reproduction code. Third-party material it builds against remains under its own license — see each case's `harness/NOTICE`. |
| Vendor/third-party source referenced or built from (e.g. Fast DDS, ROS 2) | Excluded | Governed by upstream's own license; never relicensed by this project. Never vendored into this repository — Dockerfiles build from the vendor's own published source tags. |

## Why Apache-2.0 for Code

Apache-2.0 is a permissive license, like MIT, but adds an explicit patent
grant and requires modified files to carry a notice of the change — a
stronger fit for security-research tooling that other researchers may
fork, patch, and redistribute.

## Why CC BY 4.0 for Research

CC BY 4.0 allows sharing, adaptation, and commercial reuse, provided
attribution is preserved — letting other researchers cite, teach from,
and build on published cases.

## Provenance

Each case's `manifest.yaml` records the exact commit of the author's
private research repository (ROS2Xploit) that case's evidence was cut
from, and the sanitization review that approved it for release. Only
reviewed, sanitized material is published here — the private repository
also holds unreviewed raw evidence, in-progress cases, and a separate
all-rights-reserved book manuscript, none of which this license covers
or this repository contains.
