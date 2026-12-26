# Complete skill directory

## File SKILL.md

---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Determine device states based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Refer to [Applicability Evidence](references/applicability-evidence.md) for full mappings:

### Key Device Rules:
- **breakout_groups=true**: Enable a, b, d; disable x
- **remote_attendees=true**: Enable a, d; disable x, y
- **large_meeting=true**: Enable a, b, d, c; disable f if breakout_groups=false
- **training=true**: Enable a, b, d; preserve initial states of b, d, f
- **presentation=true**: Enable a, b, c, d; disable x, y if remote_attendees=true
- **remote_attendees=true + training=true**: Enable a, b; disable x, y
- **large_meeting=true + breakout_groups=true**: Enable a, b, d; disable e, f
- **Non-required devices (e.g., f, x, y)** must be explicitly turned OFF when not needed

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Setup Workflow
1. Check initial device states and correct discrepancies first
2. Evaluate booking attributes (training, large_meeting, breakout_groups, remote_attendees, presentation)
3. Apply attribute-specific device rules from [Applicability Evidence](references/applicability-evidence.md)
4. Adjust one device at a time using `set_device()`, confirming each change with the updated on-list
5. Validate with reward feedback (1 point per correct adjustment)
6. Ensure only required devices remain on
7. Call `ready()` only after final state matches target


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Attribute-to-device configuration examples and principles
---
# Applicability Evidence

## Attribute-Driven Device Rules

| Booking Attribute       | Device State Requirement                                                                 |
|------------------------|------------------------------------------------------------------------------------------|
| presentation=true      | Devices a, b, c, d ON; x, y OFF if remote_attendees=true                                  |
| remote_attendees=true  | Devices a, d ON; x, y OFF                                                              |
| training=true          | Devices a, b, d ON; preserve initial states of b, d, f; disable y                        |
| large_meeting=true     | Devices a, b, d, c ON; disable f if breakout_groups=false                                |
| breakout_groups=true   | Devices a, b, d ON; disable e, x                                                       |
| remote_attendees=true + training=true | Devices a, b ON; x, y OFF                                                      |
| large_meeting=true + breakout_groups=true | Devices a, b, d ON; e, f OFF                                               |

## General Principles
1. Devices required by multiple attributes (e.g., a, b, d) should be activated when any associated attribute is true
2. Non-essential devices (e, f, x, y) must be explicitly deactivated when their associated attributes are false
3. Attributes not explicitly linked to devices (presentation, remote_attendees) may influence other parameters but do not directly control device states

