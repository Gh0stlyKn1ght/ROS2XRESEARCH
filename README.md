# ROS2X Research

Evidence-based security research into ROS 2 middleware and the systems
beneath robotic communication, by
[@Gh0stlyKn1ght](https://github.com/Gh0stlyKn1ght) / NEONSHELL Security
Research Group.

All testing here was performed only against disposable, owned lab
infrastructure — no third-party systems, no production robots, no
networks the author did not own or control.

## Why this exists

I started this project because reading a CVE description wasn't enough
for me. I wanted to see the failure myself, understand exactly where it
occurred in the stack, compare it directly against the vendor's own fix,
and be explicit about what the evidence actually proved versus what I
was merely assuming. ROS2X Research is the public, sanitized record of
that work.

## Scope

**ROS2X Research** is organized around a research scope map, not around
any one vendor. This is not a literal single-file traversal a command
takes at runtime — SROS2 is security tooling/configuration around DDS
Security rather than a downstream wire layer, and Gazebo is a separate
system-impact question, not a lower communication layer:

```text
ROS 2 application / robotic capability
        |
   rcl / rclcpp
        |
       rmw (ROS middleware interface)
        |
     DDS / RTPS  <-- current published cases sit here
     /       \
Fast DDS   Cyclone DDS, other rmw implementations (future)

Security plane:
SROS2 -> DDS Security / governance / permissions

System-impact plane:
ROS 2 graph -> application -> Gazebo / simulated or physical robot
```

Every case published so far reproduces a vulnerability at the **DDS/RTPS
layer**, using eProsima Fast DDS — the default rmw implementation for
current ROS 2 distributions (e.g. Jazzy; see [ROS 2's RMW implementations
page](https://docs.ros.org/en/jazzy/Installation/RMW-Implementations.html)).
That is a deliberate starting point (it is the layer closest to the wire,
the most reachable from off-host, and the layer with the clearest, most
citable public advisories), not the limit of the project. See
[Interpretation boundary](#interpretation-boundary) below and each case's
own "Interpretation Boundary" section for exactly what is and is not
established by a given case.

## Research standard

Every case here has to survive this lifecycle before it's published:

1. Start from a publicly disclosed vulnerability (a CVE or vendor
   security advisory).
2. Resolve the vendor's own affected and fixed release tags.
3. Reproduce the documented behavior against the affected release, built
   from the vendor's own tagged source.
4. Repeat the identical trigger, unchanged, against the fixed release.
5. Independently repeat the result — a second, separately executed run,
   not a re-read of the same log.
6. Preserve raw evidence (logs, exit codes, packet captures, sanitizer
   reports, environment metadata) under a canonical run ID.
7. Record the interpretation boundary — what layer was actually tested,
   and what was deliberately not claimed.
8. Sanitize before publication — strip host-identifying data, credentials,
   and any private key material, and record exactly what was removed.
9. Hash every released artifact.
10. Publish only the reviewed evidence bundle — the sanitized case
    README, reproduction instructions, redaction record, manifest, and
    hashes.

The full definitions behind each of these steps — what counts as
"reproduced," what makes a case get rejected or held back, how
interpretation boundaries are drawn — are in
[`METHODOLOGY.md`](METHODOLOGY.md).

## Cases

| CVE | Layer | Affected | Fixed | Evidence | ROS 2 integration | Robot impact |
| --- | --- | :-: | :-: | --- | --- | --- |
| [CVE-2019-15136](cases/CVE-2019-15136/README.md) | DDS Security (access control) | ✅ | ✅ | logs, pcap | Not tested | Not tested |
| [CVE-2023-39948](cases/CVE-2023-39948/README.md) | CDR encapsulation | ✅ | ✅ | logs, exit codes | Not tested | Not tested |
| [CVE-2023-50257](cases/CVE-2023-50257/README.md) | RTPS (forged disposal) | ✅ | ✅ | logs, pcap | Not tested | Not tested |
| [CVE-2024-28231](cases/CVE-2024-28231/README.md) | RTPS `DATA` payload-size | ✅ | ✅ | ASan, pcap | Not tested | Not tested |
| [CVE-2025-62799](cases/CVE-2025-62799/README.md) | RTPS `DATA_FRAG` reassembly | ✅ | ✅ | ASan, pcap | Not tested | Not tested |
| [CVE-2026-45097](cases/CVE-2026-45097/README.md) | DynamicType CDR deserialization | ✅ | ✅ | memory cap, exit codes | Not tested | Not tested |

"Affected"/"Fixed" means the documented behavior was independently
reproduced against the vendor's own affected release and the identical
trigger retested, unchanged, against the vendor's own fixed release —
see [`METHODOLOGY.md`](METHODOLOGY.md) for the exact bar. "Not tested" is
not "safe" or "unaffected" — it means that layer has not yet been
exercised by this project and no claim is made about it either way.

More cases will be added here as they clear the same review process
these did.

## Interpretation boundary

Every case in this repository reproduces a vulnerability **at the layer
its evidence actually covers** — the DDS/RTPS wire protocol, or, for one
case, a standalone in-process harness with no network at all. None of the
published cases independently demonstrate delivery through a live ROS 2
graph, failure of a specific robotic capability, physical robot impact,
or code execution beyond the documented crash. Those are separate
integration and impact questions, deliberately left open rather than
implied. Where a case's own reproduction touched a narrower or wider
boundary than this general statement, its own "Interpretation Boundary"
section is authoritative.

## Licensing

Write-ups and evidence are [CC BY 4.0](LICENSE-CONTENT.md); harness
source code is [Apache License 2.0](LICENSE). See
[LICENSING.md](LICENSING.md) for the full, path-by-path breakdown, and
each case's own `harness/NOTICE` or `artifacts/NOTICE` for third-party
attribution.

## Citation

See [`CITATION.cff`](CITATION.cff) to cite this repository or a specific
case.
