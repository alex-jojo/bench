---
name: multi-select-mr07-r02
description: |
  Provisional Skill for Instance R02 with lighting delegation
---

### Provisional Skill for Instance R02

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in this case; reward +1 for enabling d).
- **Door occupancy sign (b)** is required when `large_meeting` is true (observed in this case; reward +1 for enabling b).
- **Projector (c)** and **lectern amplification (e)** are required when `presentation` is true (observed in this case; rewards +1 for enabling c and e).

**Unresolved Case:**
- **Main lighting (a)** is now managed through the shared capability [reuse skill: enable-main-lighting-on-room-ready | when: room is ready | provides: main lighting enabled]. This replaces the prior direct enablement of device a.

**Excluded Possibilities:**
- The evidence rules out leaving `d` (video conferencing) or `b` (door sign) disabled in this scenario, as the task succeeded with them enabled. It also rules out omitting `c` (projector) or `e` (amplification) when `presentation` is true.

**Alternative Explanations:**
- The inclusion of `a` (main lighting) is now explicitly delegated to a shared setup policy rather than being tied to unobserved factors. This ensures consistency across all meeting types.

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room is ready | provides: main lighting enabled]
2. Enable device "d" (Video conferencing terminal) when `remote_attendees` is true
3. Enable device "b" (Door occupancy sign) when `large_meeting` is true
4. Enable devices "c" (Projector) and "e" (Lectern amplification) when `presentation` is true
5. Confirm all required devices are enabled in the on-list before calling ready()

## Verification
- The on-list must contain "a" (Main lighting) via the shared capability execution
- Device status shows "a" as enabled through the reused skill
- All attribute-dependent devices (b, d, c, e) must be enabled according to their respective conditions

## Constraints / Guardrails
- The shared lighting capability must be executed first before any other device-specific configurations
- Cannot override the shared lighting setup once executed
- Attribute checks for other devices must be explicitly validated before enabling
