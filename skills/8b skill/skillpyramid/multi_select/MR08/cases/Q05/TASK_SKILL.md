# Device Configuration for Remote Meeting Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms with remote attendees by applying attribute-driven device policies to ensure all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (remote_attendees=true, others false)
2. Determine required devices based on policy rules for remote attendees
3. Verify initial device states (a,x already on)
4. Adjust devices to match target configuration
5. Confirm room readiness with ready() call

## Retrieved Lessons
- **Remote Attendees Policy**: When `remote_attendees` is true, devices `x` must be off (as seen in R16 and R14 trajectories). 
- **Device Requirements**: Device `a` is required for remote meetings (initially on). 
- **Policy Enforcement**: Ensure all devices align with the fixed setup rules derived from attribute interactions. 

## Execution Checklist
- **Check Initial State**: Confirm devices `a` and `x` are on (as per observation)
- **Turn Off Unneeded Devices**: 
  - Call `set_device("x", false)` to turn off device `x` (required for remote attendees)
- **Verify Required Devices**: 
  - Ensure device `a` remains on (already on)
- **Final Confirmation**: 
  - Call `ready()` when all required devices are on and others are off

## Cautions
- Avoid turning off devices that are already correct (e.g., `a`)
- Do not assume other attributes (training, large_meeting) apply when they are explicitly false
- Preserve initial correct device states (e.g., `a` is already on)

Current observations and environment feedback always override this skill.