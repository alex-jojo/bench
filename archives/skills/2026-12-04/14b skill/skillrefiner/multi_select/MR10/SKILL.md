---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence and explicit attribute-device mappings.

## Policy Table

| Attributes                          | Required On       | Required Off      |
|------------------------------------|-------------------|-------------------|
| breakout_groups=true               | device a          | devices d, x      |
| training=true & presentation=true  | devices b, d, e   | devices f, y      |
| presentation=true & large_meeting=true | a, b, c      | d, x, e           |
| remote_attendees=true              | devices a, b      | all others        |

## Procedure

1. Evaluate booking attributes against the Policy Table to determine required device states.
2. Explicitly power on all devices listed in 'Required On' and power off all devices in 'Required Off', regardless of initial state.
3. Verify every device in the catalog matches the target state defined by the Policy Table.
4. Call ready() only after achieving the exact target state with no exceptions.

## Guardrails

- Only adjust devices explicitly listed in the Policy Table for the current attributes.
- Do not assume device states based on partial attribute correlations.
- Systematically check all devices against the policy even if initial state appears correct.