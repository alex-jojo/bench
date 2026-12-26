---
name: multi-select-mr06-r07
description: |
  Provisional Skill for Instance R07 with device-enablement delegation
---

# Provisional Skill for Instance R07

## Purpose
Delegate device enablement for breakout groups and baseline requirements using the shared atomic skill for attribute-driven device activation.

## When to Use
Triggered when `breakout_groups=true` and `large_meeting=false` (small group). Relies on `device-enablement-attributes` to handle device activation based on attributes.

## Inputs / Expected Context
- Booking attributes (`breakout_groups=true`, `large_meeting=false`)
- Current device state (all devices start off)
- Reuse reference to `device-enablement-attributes` for dynamic device enablement

## Workflow
1. [reuse skill: device-enablement-attributes | when: breakout_groups=true | provides: shared whiteboard link (f) activation]
2. Confirm device `f` (Shared whiteboard link) is enabled via the reused skill.
3. Verify baseline devices `a` (Main lighting) and `b` (Door occupancy sign) are enabled via the reused skill's `large_meeting` rule (even if `large_meeting=false` in this context, as per historical records).

## Verification
- Ensure `f` is enabled due to `breakout_groups=true`.
- Confirm `a` and `b` are enabled via the reused skill's logic (despite `large_meeting=false` in this context, as per historical records).

## Constraints / Guardrails
- Relies entirely on `device-enablement-attributes` for device activation, including `a` and `b` even when `large_meeting=false` (historical baseline requirement).
- Does not handle untested scenarios (e.g., `f` without `breakout_groups`, `a`/`b` without `large_meeting`).

## Output
A complete on-list of enabled device IDs (`f`, `a`, `b`) derived from the reused skill's attribute-driven logic, ready for final confirmation.
