# What the public evidence supports

The six cases compare Fast DDS releases in a lab. Five involve DDS
participants and one uses an in-process test. None measures ROS 2 graph
behavior, robot impact or the effectiveness of a deployment mitigation.

| Case | Observation in the released records | Limit on interpretation |
| --- | --- | --- |
| [2019-15136](cases/CVE-2019-15136/) | The affected subscriber recorded ten receipts. The fixed subscriber logged a permission rejection and zero receipts. Both controls recorded ten. | The permission bundles were withheld because they contain private keys. The exact signed grants cannot be checked from the public bundle. |
| [2023-39948](cases/CVE-2023-39948/) | The affected subscriber logged an exception and exit 139. The fixed subscriber exited zero. | The author reports exit 134 under a different capture method. The terminating signal remains unresolved. |
| [2023-50257](cases/CVE-2023-50257/) | The affected publisher logged an unmatch and zero subsequent writes in the observation window. The fixed publisher recorded five subsequent writes. | The fixed subscriber log ends at sample ten. Delivery of the five later writes remains unconfirmed. |
| [2024-28231](cases/CVE-2024-28231/) | The affected subscriber recorded 12 of 15 samples and an AddressSanitizer error. The fixed subscriber recorded all 15 without that error. | The comparison applies to the documented transport and memory policy. The third-party capture does not show the unicast input. |
| [2025-62799](cases/CVE-2025-62799/) | The affected subscriber log ends in an AddressSanitizer abort. The fixed log records continued reception. | All four container snapshots show a running container. They cannot establish application exit status. |
| [2026-45097](cases/CVE-2026-45097/) | Under the stated memory limit the affected run exited 137 and the fixed run exited zero with ten items. | Memory exhaustion is plausible. No OOM event is included. No networking was involved. |

## Terminal status and image records

The table counts files in each public artifact directory. Exit values
appear in affected / fixed order. A dash means no terminal record was
published. It says nothing about how the process ended.

| Artifacts | Terminal status files and values | Image records |
| --- | --- | --- |
| [2019-15136](cases/CVE-2019-15136/artifacts/) | — | 4 inspection files |
| [2023-39948](cases/CVE-2023-39948/artifacts/) | 4 files. Publisher 0 / 0, subscriber 139 / 0 | 2 inspection files |
| [2023-50257](cases/CVE-2023-50257/artifacts/) | — | 2 inspection files |
| [2024-28231](cases/CVE-2024-28231/artifacts/) | — | 2 inspection files |
| [2025-62799](cases/CVE-2025-62799/artifacts/) | — | 2 inspection files |
| [2026-45097](cases/CVE-2026-45097/artifacts/) | 2 files. Standalone process 137 / 0 | 2 image ID files |

The four 2025 subscriber snapshots each report `status=running exitcode=0`.
Those zeroes cannot establish how the subscriber exited.
The six terminal records above come from `.exit` files.

## Evidence gaps

Only the encapsulation and standalone cases publish explicit terminal
exit records for both versions. The other four support narrower log
observations. Missing status records remain a gap against the
[minimum evidence standard](METHODOLOGY.md#what-constitutes-sufficient-evidence).

The manifests identify a private export revision. Image IDs identify
build outputs. Neither establishes which vendor commit produced an
image. The public files lack an independently verifiable link between
those identities. The author reports separate runs, with four repeats
covering only the attack conditions. Repeat records remain private.

## Checking a checkout

Run `python3 verify_cases.py` from the repository root to check the
published case roster and SHA-256 values of the case files. When adding
a case, update the `published` set in the verifier and both tables here.
The verifier checks file membership and bytes. Reviewers still need to
compare the tables with the underlying records. Each checksum list
excludes itself. A match establishes consistency with the checked-out lists.
It cannot authenticate the publisher or compare redacted files with
their private originals. See each case's redaction record for exclusions
and transformations.
