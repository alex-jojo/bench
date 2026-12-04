---
name: multi-select-mr11-r01
description: |
  Breakout Group Setup with Reuse
---

# Breakout Group Setup with Reuse

## Purpose
Delegate breakout group device configuration to a shared skill while handling task-specific logic for other attributes.

## When to Use
Triggered when the booking attribute `breakout_groups` is true. Use [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device state] to configure devices a, b, f (on) and d, x, y (off).

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attribute `breakout_groups` is true
- Other task-specific attributes (training, presentation, etc.) may require additional logic

## Workflow
1. Check if `breakout_groups` is true.
2. If true, invoke [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device state] to handle device configuration.
3. Apply any additional task-specific device adjustments for attributes like training or presentation after the breakout group configuration is complete.

## Verification
- Confirm devices a, b, f are on and d, x, y are off via the shared skill's output.
- Validate other task-specific device states (if any) are correctly applied after breakout group configuration.

## Constraints / Guardrails
- This skill only delegates breakout group configuration; other device logic must be handled separately.
- The shared skill `breakout-group-device-configuration` must be available and correctly implemented.

## Output
- Final on-list containing a, b, f (on) and excluding d, x, y (off), with any additional task-specific device states applied.
