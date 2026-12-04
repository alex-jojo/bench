---
name: multi-select-mr07-r12
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Observations from Trajectory R12:**
- **Booking Attributes:** `presentation: true`, `training: true`, `remote_attendees: false`, `large_meeting: false`, `breakout_groups: false`.
- **Initial On Devices:** `["a", "c", "f", "y"]`.
- **Final On Devices (Target State):** `["a", "b", "c", "e"]`.
- **Key Actions:** Turned **on** devices `b` and `e`, and **off** devices `f` and `y`.

**Supported Rule:**
- When `presentation` and `training` are both **true**, and `remote_attendees`, `large_meeting`, and `breakout_groups` are **false**, the required devices are **a, b, c, e**. This aligns with enabling presentation/training tools (e.g., projector, screen, laptop, microphone) while disabling non-essential devices (e.g., `f`/`y`, possibly for remote or breakout use).

**Applicability:**
- This rule applies to bookings with **presentation + training** and **no remote attendees, large groups, or breakout sessions**.

**Unresolved Alternatives:**
- **Untested Possibilities:** Could `a`, `b`, or `c` be required for other attributes (e.g., `large_meeting`)? Could `e` be tied to `remote_attendees`? These remain untested here.
- **Excluded Possibilities:** The evidence rules out `f` and `y` being required in this configuration (they were explicitly turned off). Other attributes (e.g., `breakout_groups`) do not apply here, so their influence is not confirmed.

**Caveats:**
- A single example cannot establish an **always/never** rule. For instance, `e` might also be required for `remote_attendees` in other contexts, but this case does not test that.
- Alternative explanations (e.g., `a`/`c` being always-on for general use) are possible but not contradicted by this data.
