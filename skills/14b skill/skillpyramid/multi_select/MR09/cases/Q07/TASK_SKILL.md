# Room Setup for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting Room Configuration for training sessions with explicit device state management based on historical patterns and venue policy.

## Possible Strategies
Evaluate device states against training-specific policy rules using booking attributes and historical patterns from retrieved skills. Focus on turning on required devices for training and turning off non-essential devices.

## Retrieved Lessons
- multi-select-mr09-r07: Breakout group configuration patterns indicate training sessions often require specific device states (a, b, c on; f, y off when presentation is active)
- multi-select-mr09-r16: Training device state management shows that when presentation and remote_attendees are true, devices a, b, c, d are on and f, x are off
- multi-select-mr09-r11: Non-breakout device disablement protocols suggest f and y should be off when not needed for breakout groups or large meetings

## Execution Checklist
1. Verify current device states: c, e, f, y are on (from initial observation)
2. Determine required device states for training:
   - Based on historical patterns, assume a, b, c should be on
   - Based on multi-select-mr09-r07 and r11 patterns, assume f and y should be off
   - Assume e should be off (not explicitly mentioned in patterns but needs to be off if not required)
3. Execute device adjustments:
   - Set device a to on (if not already on)
   - Set device b to on (if not already on)
   - Ensure device c remains on (already on)
   - Set device e to off
   - Set device f to off
   - Set device y to off
4. Confirm all required devices are on and others are off
5. Call ready() to finalize configuration

## Cautions
- This skill assumes device requirements based on historical patterns when explicit policy rules are not provided
- Requires explicit policy rules for device-attribute mappings not provided in context
- May need to infer from historical patterns in retrieved skills when direct information is missing
- If any device adjustment fails (ok: false), re-evaluate the configuration

Current observations and environment feedback always override this skill.