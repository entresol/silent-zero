---
type: source
id: nd-arm-device-connect
status: reviewed
read: partial
kind: design
sources: [nd-arm-device-connect]
updated: 2026-12-17
---

# Arm: Device Connect

GitHub repository [arm/device-connect](https://github.com/arm/device-connect), Apache-2.0, read at commit `84d2447` of 15 September 2026, the latest on 17 December 2026. Read in part: the README, the module `security/acl.py`, the registry service `registry/service/main.py` and the headers of the two transport ACL modules. Not read: the rest of the code, the docs and the tests.

## What it shows

- **What it is.** The README calls it "an open-source protocol by Arm for connecting devices, robots, and AI agents". It is a set of Python packages: a device SDK, agent tools and a server with a registry, security and state management. Devices talk to each other directly or through a router, over Zenoh, NATS or MQTT. Arm contributed it to [[model-hardware-standard|MHS]] ([[2026-arm-anthropic-join-forces]]).
- **Security, as the README states it:** encryption in transit (TLS and mTLS), JWT and NKey authentication for NATS, device commissioning with a PIN, and per-device ACLs. The README calls this "an area of active development".
- **The ACL model** (`acl.py`). Per device it says who may see the device in discovery, who may subscribe to each event and who may call each function. Each entry lists allowed and denied callers as patterns of device ids. A global deny list overrides every allow. A function may carry the flag `require_approval`, "If true, function calls require human approval". By default only callers named `orchestrator-*` may call functions or subscribe.
- **Where the ACLs are applied** (`registry/service/main.py`). The registry filters discovery results by ACL, "permissive by default". A comment says the requester id "is supplied by the caller, not extracted from authenticated credentials", and calls the ACL "opt-in and primarily a server-side hint".
- **Tenant isolation at the transport.** The Zenoh router's ACL plugin checks the TLS certificate's common name, and for MQTT a Mosquitto password file and ACL confine each device's user name to its tenant's topics; both separate tenants from each other, not one function from another.

## How

An open-source code base. These findings come from reading code at one commit, without running it.

## Limits

What the README says itself: security is under active development.

A careful reader adds:

- **The per-function check and the approval flag** (`can_call_function`, `check_function_call`, `require_approval`) appear, by GitHub's code search on 17 December 2026, only in `acl.py`, its tests and a generated class map. The reading found no call site that blocks a function call by ACL or waits for a human. This rests on the search and the files read, not on a full reading.
- **Device Connect is not the MHS specification.** It is one contribution to it, and MHS is unpublished. What MHS takes from it, and how, is not public.
- **No time in the model.** An ACL entry has no expiry. Revocation means editing the list; the reading found nothing that ends a call already under way.

## Against the wiki

- [[reference-monitor]]: the ACL as read is advisory for discovery and not a mediation of every call. It does not meet the always-invoked condition.
- [[object-capabilities]]: the model grants by caller identity, as an ACL does, not by a token the caller holds. A caller that names itself is the opening a [[confused-deputy]] uses.
- [[openshell]]: a neighbour that also grants by resource, with an approval path for new rules.

## For zOS

Our reading: the code shows where industry starts. There are permissions per device and function, a flag for human approval, and identity at the transport. What the [[broker]] has to supply is a mediation that cannot be bypassed and grants that expire. No `design/` page changes state.
