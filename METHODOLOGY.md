---
title: Methodology
description: The definitions behind ROS2X Research's affected-versus-fixed reproduction standard — what counts as reproduced, affected, fixed, and sufficient evidence, and what gets a case rejected, held back, or bounded.
---

# Methodology

This page defines the terms behind the ten-step research standard in the
[repository root README](README.md#research-standard). It exists so that
"reproduced" and "affected" mean the same specific thing in every case
here, instead of drifting case to case.

## What counts as reproduced?

A vulnerability is reproduced when a specific, documented trigger is sent
or executed against a build of the vendor's own affected release, and the
vendor-described behavior is observed and captured as evidence — a crash,
a sanitizer report, a rejected/accepted message, a resource-exhaustion
kill, or an equivalent concrete, logged outcome. A theory about what
*should* happen is not a reproduction. The trigger, the target build, and
the observed outcome are all recorded together under one canonical run ID.

## What counts as affected?

A release is "affected" only if it is built from the vendor's own tagged
source for that release (never a description of the release, and never a
vendored copy), and the documented trigger is confirmed against that
exact build. A commit preceding a fix needs its own evidence of impact.

The target code under study must remain vendor-authentic. Document
changes to examples, configuration and instrumentation, including how
they constrain the finding. A source diff describes the changes supplied
for review. It cannot establish the contents of a historical binary.
See the [case evidence review](EVIDENCE.md).

## What counts as fixed?

A fixed comparison uses a vendor release identified as patched on the
relevant release line. The same test condition must be compared across
versions. Report the observed outcome and any differences in setup.
Reserve claims of identical bytes for comparisons backed by byte records.
A successful comparison cannot establish safety across other deployments.

## What counts as independently repeated?

A repeat is a separate execution by the author. Distinguish a fresh
process from a fresh build and a partial repeat from a full repeat.
The manifests identify private repeats. Four describe only the attack
sub-runs. No public repeat bundle establishes build independence or
replication by a second researcher. See [EVIDENCE.md](EVIDENCE.md).

## What constitutes sufficient evidence?

The minimum for a complete record is process output and terminal status
for every role, a run identifier, and metadata linking runtime image
identity to the resolved vendor commit. A container snapshot taken while
running cannot establish a child process exit. Record missing fields
explicitly. Historical gaps remain open even when a log supports a
narrower observation.

Preserve raw evidence privately and unchanged. Public copies may be
redacted or abridged. Describe each transformation in the case redaction
record and hash the released bytes. Readers can check the public files
against the lists. Comparison with private originals requires access to
those originals.

## What gets sanitized?

Before any bundle is published, every file is individually reviewed and
excluded or transformed if it contains: host paths, hostnames, or
usernames; IP addresses outside the disposable lab's own internal-only
Docker bridge; credentials or tokens; and, without exception, **private
key material** — including vendor-shipped demo/example keys that are
already public elsewhere. Each case's `redaction.md` records exactly what
was reviewed, what was excluded, and why, so the exclusion is auditable
rather than silent.

## What causes a case to be rejected or reworked?

- The harness or instrumentation changes the vulnerable code path itself
  (an early attempt at CVE-2023-39948 used a statically-generated type
  that didn't exercise the patched `DynamicPubSubType` path at all; that
  run was discarded and the harness rebuilt around a custom dynamic type
  instead — see that case's Scope and `redaction.md`).
- The result can't be independently repeated.
- The affected-versus-fixed contrast isn't clean — for example, if a
  configuration change needed to trigger the bug also happens to touch
  the vulnerable code path itself, the case is reworked until the changed
  configuration is provably unrelated (documented per-case, e.g.
  CVE-2024-28231's Scope section, which confirms the vulnerable function
  was unmodified by the required transport/memory-policy changes).

## What causes a case to stay private (not published here)?

A case stays in the private research workspace, unpublished, when:

- No tagged vendor fix release exists yet to compare against — only an
  affected build, with no "fixed" side of the comparison, isn't an
  affected-versus-fixed case. It's held until a tagged fix ships.
- The evidence hasn't cleared sanitization review yet.
- The case is still in progress and hasn't reached a closed,
  independently repeated result.

## How are interpretation boundaries determined?

Every case's claim is bounded to the exact layer its own evidence
actually covers — for most cases here, the DDS/RTPS wire protocol between
two disposable containers; for one case, a standalone in-process harness
with no network at all. The boundary statement then explicitly names what
was *not* independently tested rather than leaving it implicit: delivery
through a live ROS 2 graph, a specific robotic capability, physical robot
impact, remote reachability over a real network, or code execution beyond
the documented crash. A case is not permitted to claim a layer it didn't
actually exercise, even when that layer seems like an obvious consequence
of the one that was tested.

## Where this is applied

For the historical cases, consult [the evidence review](EVIDENCE.md) and
each case's own `manifest.yaml` (bundle metadata and review record),
`redaction.md` (sanitization record), and "Interpretation Boundary"
section (the claim's actual bounds) for that case's specific application
of it.
