---
name: multi-select-mr06-r19
description: |
  Provisional Skill: Large Meeting Breakout Setup with Reuse
---

# Large Meeting Breakout Setup with Reuse

## Purpose
Delegate device enablement for large meetings with breakout groups and presentations to a shared atomic skill, ensuring consistent lighting, occupancy signaling, and whiteboard linkage.

## When to Use
Triggered for large meetings (large_meeting = true) with breakout groups (breakout_groups = true) and presentation needs (presentation = true).

## Inputs / Expected Context
- Booking attributes: large_meeting = true, breakout_groups = true, presentation = true
- Device state: All devices start off
- Reuse reference to `device-enablement-attributes` for automatic device enablement

## Workflow
1. [reuse skill: device-enablement-attributes | when: large_meeting=true, breakout_groups=true, presentation=true | provides: automatic device enablement]
2. Confirm the shared skill enables:
   - `c` (Projector) for presentation
   - `f` (Shared whiteboard link) for breakout groups
   - `a` (Main lighting) and `b` (Door occupancy sign) for large meetings
3. Verify the on-list contains exactly `a`, `b`, `c`, and `f` for this configuration

## Verification
- Ensure `device-enablement-attributes` is called with the correct attributes
- Confirm the on-list matches the shared skill's output for large_meeting, breakout_groups, and presentation
- Validate no extraneous devices are enabled beyond those specified by the shared rules

## Constraints / Guardrails
- This skill only triggers the shared device-enablement logic for large meetings with breakout groups and presentations
- Does not handle device disablement or override the shared skill's rules
- Assumes the shared skill correctly implements all attribute-to-device mappings

## Output
A confirmed on-list containing `a`, `b`, `c`, and `f` enabled through the `device-enablement-attributes` skill, ready for final room readiness confirmation.
