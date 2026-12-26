# Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups and a presentation by adjusting device states according to booking attributes and historical patterns.

## Possible Strategies
1. Apply standard breakout group configuration (devices a/b on, d/x off)
2. Address presentation-specific requirements (if any)
3. Verify all devices match the target state before calling ready()

## Retrieved Lessons
- **device-configuration-breakout-groups**: Enforces a/b on, d/x off when breakout_groups = true
- **multi-select-mr05-r14**: Suggests activating device e for presentation (though not explicitly confirmed)

## Execution Checklist
- **Check breakout_groups**: 
  - Ensure devices a and b are on (already on)
  - Ensure devices d and x are off (d is on, x status unknown)
- **Check presentation requirements**: 
  - If presentation is true, activate device e (already on)
- **Verify final state**: 
  - All required devices (a, b, e) must be on
  - All other devices (d, x) must be off
- **Call ready()**: Only after confirming all device states match the target configuration

## Cautions
- Assumes no additional device requirements beyond retrieved patterns
- May need manual adjustment if presentation-specific devices are not covered in historical data
- Verify device x status even if not initially reported as on

Current observations and environment feedback always override this skill.