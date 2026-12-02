

## Device Attribute Mapping
When determining device states:
1. For presentation=true, ensure devices a and b are on
2. For remote_attendees=true, ensure devices c and d are on
3. For training=true, ensure devices e and f are on
4. For large_meeting=true, ensure devices g and h are on
5. For breakout_groups=true, ensure devices i and j are on
Always verify device state against all applicable attributes before setting.

## Policy Enforcement
Always verify device state against booking attributes before activation. Only activate devices explicitly required by attribute combinations.

## Iterative Adjustment
Process devices one at a time using set_device. Use reward feedback to confirm each action's success. Prioritize correcting devices that are initially in the wrong state to maximize process rewards.

## Final Confirmation
Call ready() exclusively after all required devices are properly configured (on) and all others are explicitly turned off. Reserve one action call for this final confirmation step.
