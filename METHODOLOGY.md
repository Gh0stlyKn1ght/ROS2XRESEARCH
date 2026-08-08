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
exact build. Where an advisory names a resolving commit rather than a
tag, the affected build is the last commit before that resolving commit
on the same line.

**The vulnerable target code path must remain vendor-authentic.** Harness,
example, configuration, or attacker-side source changes are permitted
only when they do not alter the vulnerable behavior being claimed, and
are explicitly documented as unrelated to it. Two published cases do
this and say so: CVE-2019-15136's attacker build short-circuits only the
*attacker's own* local partition self-check (never the defender's, and
never the vendor's `check_remote_datawriter` check actually under test —
see that case's Scope); CVE-2024-28231 forces UDPv4-only transport and a
specific memory policy on the harness, with the vulnerable
`MessageReceiver::proc_Submsg_Data` confirmed unmodified by either change
(see that case's Scope and its `artifacts/HelloWorld*.cpp.diff`). A
change to the code path the case is actually claiming a result about is
never permitted, documented or not — that's what makes a case get
[rejected or reworked](#what-causes-a-case-to-be-rejected-or-reworked).

## What counts as fixed?

Symmetric to "affected": built from the vendor's own tagged fixed
release, and the *identical* trigger — same bytes, same construction, no
adjustment — is retested against it, unchanged, in the same harness. If
the fixed build required a different trigger to exercise the same code
path, that is not a valid affected-versus-fixed pair.

## What counts as independently repeated?

A second, separately executed run — fresh containers, no shared process
state or cached artifacts from the first run — that reproduces the
**claim-bearing outcome** the case actually relies on. Re-reading the
same log twice, or a retry that reuses the first run's build output,
does not qualify. This does not require repeating every sub-run in the
original matrix: a case whose claim rests on the attack condition (the
crash, the rejection, the resource-exhaustion kill) needs that condition
independently reproduced, not necessarily its paired controls too, and
a case whose claim rests on the full affected-versus-fixed contrast
needs the full matrix repeated. Every published case's `manifest.yaml`
records the canonical run plus at least one independent repeat under
`source_evidence`, and states the repeat's actual scope explicitly —
for example, CVE-2025-62799's independent repeat is recorded as
"attack sub-runs only," because the crash it reproduces is the outcome
that case's claim depends on, not the paired clean controls. Even when
only the canonical run's artifacts are the ones released, the
independent repeat's scope is never left ambiguous.

## What constitutes sufficient evidence?

At minimum: raw process output (stdout/stderr) for every role in the
reproduction, exit codes, and environment/image-identity metadata tying
the run to a specific vendor commit. Where the vulnerability class
supports it, that's strengthened with a sanitizer report (AddressSanitizer
heap-buffer-overflow output, for example), a packet capture, or a
resource-limit outcome (a container killed under a declared memory cap).
Evidence is preserved raw and unmodified — released artifacts are
byte-identical copies of the source run's files, never edited to read
more cleanly.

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

Every published case in [`cases/`](cases/) follows this standard; see
each case's own `manifest.yaml` (bundle metadata and review record),
`redaction.md` (sanitization record), and "Interpretation Boundary"
section (the claim's actual bounds) for that case's specific application
of it.
