# Room Setup Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (presentation, remote_attendees, breakout_groups) and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (presentation=true, remote_attendees=true, breakout_groups=true)
2. Apply device rules based on attribute combinations
3. Compare with initial on-list [a,b,c,d,f]
4. Sequentially adjust switches to target state
5. Confirm readiness with ready() call

## Retrieved Lessons
- Use booking attributes to determine device requirements
- Apply rules for presentation (turn on x/b, turn off f/x), remote_attendees (turn on a/d/f, turn off f/x), breakout_groups (turn on b/d, turn off f/y)
- Resolve conflicts by prioritizing attribute-specific rules

## Execution Checklist
- **Check presentation=true**: 
  - Turn on x and b
  - Turn off f and x
- **Check remote_attendees=true**: 
  - Turn on a, d, f
  - Turn off f and x
- **Check breakout_groups=true**: 
  - Turn on b and d
  - Turn off f and y
- **Compare with initial on-list [a,b,c,d,f]**:
  - a: already on ✅
  - b: already on ✅
  - c: not required ❌ (turn off)
  - d: already on ✅
  - f: conflicting rules (on/off) ❌ (turn off)
  - x: conflicting rules (on/off) ❌ (turn off)
  - y: not required ❌ (turn off)
- **Adjust switches**:
  1. set_device("c", false)
  2. set_device("f", false)
  3. set_device("x", false)
  4. Call ready() when all required devices are on and others are off

## Cautions
- Initial state may already match target state
- Conflicting rules for f and x require prioritization based on attribute-specific rules
- Must account for device state transitions and call limits
- If all switches start correct, room can succeed with zero process points

Current observations and environment feedback always override this skill.