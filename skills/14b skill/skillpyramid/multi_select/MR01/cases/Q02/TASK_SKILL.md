# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting Room Setup: Configure devices according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using the fixed setup policy.

## Possible Strategies
1. **Attribute Analysis**: Evaluate booking attributes (presentation=true, others=false) to determine device requirements.
2. **Policy Application**: Use observed rules from historical data (e.g., presentation=true may require turning off device d).
3. **State Adjustment**: Modify devices one at a time using set_device() based on policy rules.
4. **Final Verification**: Confirm readiness when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr01-r07**: When presentation=true, device d should be turned off (observed in R09 where d was on initially but needed to be off).
- **multi-select-mr01-r09**: Presentation=true may require devices a, b, e to be on and d to be off (based on R09's rule for presentation=true).
- **multi-select-mr01-r20**: Devices not mentioned in the on-list (c, f, x, y) should be off unless required by specific attributes (none apply here).

## Execution Checklist
1. **Initial State Check**: Current on-list is [a, b, d, e]. Verify against policy rules.
2. **Adjust Device d**: Turn off device d (as per R09's rule for presentation=true).
3. **Verify Other Devices**: Ensure devices c, f, x, y are off (not in initial on-list).
4. **Confirm Readiness**: Call ready() when all required devices (a, b, e) are on and others (d, c, f, x, y) are off.

## Cautions
- **Provisional Rules**: Rules are based on limited historical data (e.g., R09's rule for presentation=true may not be universally applicable).
- **No Explicit Commands**: Action_space is empty; rely on inferred policy rules without concrete command references.
- **Single Episode Limitation**: A single example cannot confirm always/never rules (e.g., device d may require special handling in other contexts).

Current observations and environment feedback always override this skill.