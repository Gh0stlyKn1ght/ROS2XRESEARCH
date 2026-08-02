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
| [CVE-2023-39948](cases/CVE-2023-39948/README.md) | eProsima Fast DDS, CDR encapsulation handling | Affected `v2.6.4` crashes on a malformed CDR header (uncaught exception); fixed `v2.6.5` rejects it safely. |

More cases will be added here as they clear the same review process this
one did.

## Licensing

Write-ups and evidence are [CC BY 4.0](LICENSE-CONTENT.md); harness
source code is [Apache License 2.0](LICENSE). See
[LICENSING.md](LICENSING.md) for the full, path-by-path breakdown, and
each case's own `harness/NOTICE` for third-party attribution.
