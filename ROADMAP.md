---
title: Roadmap
description: The research phases ROS2X Research follows, an honest maturity rating for each published case, and the questions driving the work forward.
---

# Roadmap

This page names where ROS2X Research is headed and rates what's actually
been done so far against it. It is a plan, not a claim — a phase or a
case's maturity level only moves once evidence for it is published under
[`cases/`](cases/), following the standard in
[`METHODOLOGY.md`](METHODOLOGY.md).

## Research questions

The work is organized around a small set of open questions, not around
collecting CVEs:

1. Which documented DDS/RTPS middleware vulnerabilities are actually
   reachable through a normal ROS 2 deployment, as opposed to only a
   synthetic two-container harness?
2. When a middleware-level failure occurs, which specific ROS 2 graph
   behavior breaks first — discovery, a particular topic's delivery,
   parameter access, something else?
3. What does that failure look like from a robotic capability's point of
   view (command delivery, sensor telemetry, control loop timing), not
   just from the middleware process's point of view?
4. Which existing architectural controls — SROS2, QoS policy, network
   segmentation, watchdogs — actually contain a given failure, and which
   only look like they would?
5. Does any of this generalize across DDS implementations (Fast DDS
   versus Cyclone DDS versus others), or is each vulnerability's
   real-world reachability specific to one vendor's implementation?

## Phases

This is vertical validation, not horizontal expansion: each phase takes
the *same* already-reproduced evidence one layer further up the stack,
rather than adding new vulnerabilities or new technologies to chase.

```text
Phase I    DDS/RTPS affected-versus-fixed reproduction     done — 6 cases
Phase II   ROS 2 graph integration                          not started
Phase III  Simulated robotic impact (Gazebo)                not started
Phase IV   SROS2 / architectural mitigation validation      not started
Phase V    Other middleware, embedded, and perception       not started
```

**Phase I — DDS/RTPS affected-versus-fixed reproduction.** Reproduce a
documented vulnerability against the vendor's own affected release inside
a disposable, owned, non-actuating environment, then retest the same
condition against the vendor's fixed release. See the [evidence review](EVIDENCE.md) for the limits of each comparison.

**Phase II — ROS 2 graph integration.** Take a vulnerability already
validated in Phase I and reproduce it against a real `rclcpp`/`rclpy`
participant inside an actual ROS 2 graph, instead of two bare DDS
containers. The question this phase answers: does the vulnerability
reach a real ROS 2 node at all, and if so, what does that node's own
behavior do in response (unmatch, hang, restart, silently drop data)?
Once one case completes this phase, its experimental method — how the
graph was built, what was instrumented, what counted as a measurable
effect — gets extracted into a standalone `ROS2-INTEGRATION-METHODOLOGY.md`
so every later Phase II case follows the same standard instead of each
reinventing its own.

**Phase III — Simulated robotic impact (Gazebo).** Take a Phase-II result
and observe it through a simulated robot: does `/cmd_vel` stop arriving,
does sensor telemetry disappear, does a controller enter a safe state or
keep acting on stale data, how long until recovery. This is where a
middleware-level finding becomes a robotics-security finding instead of
staying a DDS finding.

**Phase IV — SROS2 / architectural mitigation validation.** For a
vulnerability that reached Phase II or III, test whether SROS2, QoS
policy, network segmentation, or another architectural control actually
contains it, under the same bounded, evidence-first standard as the
original reproduction.

**Phase V — Other middleware, embedded, and perception.** Alternate DDS
implementations (Cyclone DDS and others), micro-ROS/embedded
participants, and sensor/perception pipelines (camera, depth, point
cloud topics). Named here as the honest next horizontal question once
the vertical path is proven for at least one case, not before — this
phase does not start by adding a new technology for its own sake.

## Case maturity model

Every published case is rated against this scale. The rating reflects
the author’s reported test scope. The ratings do not certify independent
third-party replication or completeness of the public records.

| Level | Meaning |
| --- | --- |
| L1 | Vendor vulnerability reproduced against the affected release |
| L2 | Same test condition retested against the vendor's fixed release |
| L3 | Reproduced against a real ROS 2 graph participant, not a bare DDS harness |
| L4 | A specific ROS 2 application-level consequence observed and evidenced |
| L5 | Consequence observed in a simulated robotic system (Gazebo) |
| L6 | An architectural mitigation tested and evidenced against the same trigger |

**Current state:** all six published cases sit at **L1/L2** — see each
case's own "Interpretation Boundary" section, which already says this in
prose. None have been advanced to L3 or beyond yet. The root README's
`ROS 2 integration` / `Robot impact` columns track the same thing.

## What this roadmap deliberately doesn't include

No contribution guide, issue templates, badges, or a general FAQ. This is
a research archive with one author and a defined evidence standard, not
a community software project — adding that scaffolding wouldn't serve
either audience of this repository (researchers checking the evidence,
or readers following the work).
