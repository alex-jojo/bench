# Room Setup for Presentation-Driven Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with a presentation, ensuring required devices are on and others are off based on attribute-based rules.

## Possible Strategies
1. Evaluate booking attributes (presentation: true, others: false)
2. Apply presentation-specific device rules from retrieved skills
3. Adjust devices to match target states
4. Confirm completion with ready()

## Retrieved Lessons
- **Presentation Requirements**: When `presentation: true`, device `a` must be on (already on in initial state). 
- **Device Adjustments**: For `presentation: true` and `large_meeting: false`, device `e` should remain on (as seen in R09 trajectory). 
- **Unnecessary Devices**: Devices not required for presentation (e.g., `b`, `d`) should be turned off to match policy requirements.

## Execution Checklist
1. **Verify Initial State**: Confirm devices `a`, `b`, `d`, `e` are on.
2. **Adjust Devices**:
   - Leave `a` on (required for presentation).
   - Turn off `b`, `d` (not required for presentation).
   - Leave `e` on (confirmed in R09 as correct for presentation).
3. **Call `ready()`**: When all required devices are on and others are off.

## Cautions
- Assume presentation requires specific devices even if other attributes are false.
- Verify initial device states against target configuration.
- Limit device adjustments to necessary changes.
- Reserve final `ready()` call for confirmation.

Current observations and environment feedback always override this skill.