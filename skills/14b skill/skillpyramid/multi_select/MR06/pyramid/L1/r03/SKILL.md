---
name: multi-select-mr06-r03
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Ensure device e is on when presentation is true, and delegate breakout group device configuration to a shared skill when applicable.

## When to Use
When **presentation** is true, regardless of other attributes. Breakout group configuration is handled via reuse when **breakout_groups** is true.

## Inputs / Expected Context
- Current booking attributes (especially **presentation** and **breakout_groups**)
- Initial device state (on-list)
- Policy rules for device configuration based on **presentation** and **breakout_groups**

## Workflow
1. Check if **presentation** is true
2. If **presentation** is true:
   a. Ensure **device e** is on (turn on if off)
   b. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device toggles]
3. Verify all required devices are in the correct state

## Verification
Confirm that:
- **Device e** is on when **presentation** is true
- Breakout group device configuration is applied via reuse when **breakout_groups** is true
- No conflicting device states exist

## Constraints / Guardrails
- This skill is a provisional rule for **presentation**-driven device configuration
- Breakout group configuration is delegated to the shared skill
- Cannot be used independently of other setup rules

## Output
A room state where **device e** is on when **presentation** is true, and breakout group devices are configured as needed via reuse.
