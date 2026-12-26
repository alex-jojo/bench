# Meeting Room Setup Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes and initial device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (presentation: true, others: false)
2. Apply policy rules for presentation attribute
3. Adjust devices from initial on-list to match target states
4. Confirm readiness using ready() call

## Retrieved Lessons
- Use device 'a' for presentation (from multi-select-mr10-r11)
- Turn off non-essential devices when no specific requirements apply
- Follow the fixed setup policy for device states

## Execution Checklist
1. **Verify Presentation Requirement**: 
   - Confirm device 'a' is on (already on in initial state)
2. **Turn Off Non-Essential Devices**:
   - Set device 'b' to off
   - Set device 'd' to off
   - Set device 'e' to off
3. **Confirm Readiness**:
   - Call ready() when all required devices are on and others are off

## Cautions
- Assumes device 'a' is the only required device for presentation
- May need adjustment if additional devices are required for unobserved policies
- Final device states depend on the fixed setup policy not fully specified in retrieved skills

Current observations and environment feedback always override this skill.