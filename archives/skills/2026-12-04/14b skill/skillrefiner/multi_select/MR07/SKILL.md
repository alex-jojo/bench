---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Policy Rules

### Core Device Mappings
| Device | On Condition | Off Condition |
|--------|--------------|---------------|
| a | presentation=true, training=true | breakout_groups=true (unless training=true) |
| b | training=true, breakout_groups=true | remote_attendees=true |
| c | large_meeting=true | breakout_groups=true |
| d | remote_attendees=true | breakout_groups=true and remote_attendees=false |
| e | training=true | presentation=true |
| f | breakout_groups=true | (no explicit off condition) |
| x | remote_attendees=true | breakout_groups=true and remote_attendees=false |
| y | presentation=true | training=true or breakout_groups=true |

### Composite Rules
1. When breakout_groups=true: 
   - Devices [a, b, f] must be on
   - Devices [d, x, y] must be off (unless remote_attendees=true)
2. When training=true: 
   - Devices [a, b, e] must be on
   - Devices [d, y] must be off
3. When presentation=true: 
   - Devices [a, c] must be on
   - Device [y] must be off

## Procedure

1. Evaluate all five booking attributes (presentation, remote_attendees, large_meeting, training, breakout_groups)
2. For every device in the catalog:
   a. Check if any policy rule explicitly requires it to be on/off
   b. Apply the most specific rule (priority: composite > core)
   c. If no rule applies, maintain initial state
3. Systematically verify each device against the policy table
4. Make device changes one at a time
5. Only call ready() when all devices match the policy-derived target state