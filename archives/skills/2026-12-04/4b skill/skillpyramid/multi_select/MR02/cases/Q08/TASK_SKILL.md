# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large meeting based on booking attributes and initial device states.

## Possible Strategies
1. Identify devices required by the large meeting attribute.
2. Check initial device states against the policy.
3. Adjust devices to match the target configuration.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **Large meeting** typically requires devices like `d` and `e` to be on.
- **Devices `f` and `y`** are off when `large_meeting` is true.
- **Device `c`** may not be required if not tied to any attribute combination.

## Execution Checklist
1. **Check initial on-list**: `c`, `e`, `f`, `y`.
2. **Required devices** for `large_meeting`:
   - `d` (on if required by large meeting).
   - `e` (already on).
   - `a` (if required by presentation + large meeting, but presentation is false).
3. **Turn on** `d` and `a` if not already on.
4. **Turn off** `c`, `f`, `y` if not required.
5. Confirm all required devices are on and others are off via `ready()`.

## Cautions
- Assume device mappings align with attributes.
- Overrides initial state if conflicting.
- Do not assume device requirements unless explicitly stated in policy.
- Use `ready()` only once after confirming target state.

Current observations and environment feedback always override this skill.