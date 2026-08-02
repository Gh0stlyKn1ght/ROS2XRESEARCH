# ROS2X Research

Published, sanitized security-research findings from a personal ROS 2 and
robotics-security research project, by
[@Gh0stlyKn1ght](https://github.com/Gh0stlyKn1ght) / NEONSHELL Security
Research Group.

Each case here is an **affected-versus-fixed reproduction**: a documented
vulnerability is exercised against the vendor's own affected release
inside a disposable, owned, non-actuating environment, then retested
under the identical condition against the vendor's fixed release. Every
case includes the exact reproduction source, sanitized raw evidence
(logs, exit codes, image and network metadata), and a redaction record
describing exactly what was reviewed and excluded before release.

All testing here was performed only against disposable, owned lab
infrastructure — no third-party systems, no production robots, no
networks the author did not own or control.

## Cases

| Case | Component | Result |
| --- | --- | --- |
| [CVE-2019-15136](cases/CVE-2019-15136/README.md) | eProsima Fast DDS, DDS Security access control | Affected `v2.0.3` delivers data to a publisher denied its declared partition; fixed `v2.1.0` rejects the match. |
| [CVE-2023-39948](cases/CVE-2023-39948/README.md) | eProsima Fast DDS, CDR encapsulation handling | Affected `v2.6.4` crashes on a malformed CDR header (uncaught exception); fixed `v2.6.5` rejects it safely. |
| [CVE-2023-50257](cases/CVE-2023-50257/README.md) | eProsima Fast DDS, DDS Security / RTPS disposal handling | A forged disposal message permanently disconnects a match on affected `v2.6.6`; fixed `v2.6.7` is unaffected. |
| [CVE-2024-28231](cases/CVE-2024-28231/README.md) | eProsima Fast DDS, RTPS `DATA` payload-size handling | A forged submessage underflows a size calculation and crashes affected `v2.6.7`; fixed `v2.6.8` is unaffected. |
| [CVE-2025-62799](cases/CVE-2025-62799/README.md) | eProsima Fast DDS, RTPS `DATA_FRAG` reassembly | A forged fragment heap-overflows affected `v3.4.0` (confirmed via AddressSanitizer); fixed `v3.4.1` is unaffected. |
| [CVE-2026-45097](cases/CVE-2026-45097/README.md) | eProsima Fast DDS, DynamicType CDR deserialization | An oversized declared sequence length exhausts a capped memory budget on affected `v3.6.1`; fixed `v3.6.2` clamps it safely. |

More cases will be added here as they clear the same review process
these did.

## Licensing

Write-ups and evidence are [CC BY 4.0](LICENSE-CONTENT.md); harness
source code is [Apache License 2.0](LICENSE). See
[LICENSING.md](LICENSING.md) for the full, path-by-path breakdown, and
each case's own `harness/NOTICE` for third-party attribution.
