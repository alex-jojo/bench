---
name: multi-select-mr07-r15
description: |
  Skill: Projector Requirement for Presentations with Breakout Group Support
---

### Skill: Projector Requirement for Presentations with Breakout Group Support

**Purpose**  
Ensures device `x` (projector) is on when `presentation` is true, while reusing shared logic for breakout group device activation.

**When to Use**  
This rule applies when `presentation: true`, regardless of other attributes. It also delegates breakout group device activation to a shared skill.

**Inputs / Expected Context**  
- The booking attribute `presentation` must be true.  
- The current room state may have device `x` in any initial state.  
- The booking attribute `breakout_groups` may be true or false.  

**Workflow**  
1. Check if `presentation` is true.  
2. If true:  
   a. [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups is true | provides: activates devices a and b for breakout groups]  
   b. Ensure device `x` is explicitly turned **on**.  
3. Leave all other devices unchanged unless required by separate rules.  

**Verification**  
- Confirm device `x` is in the `on` state after execution.  
- If `breakout_groups` is true, confirm devices `a` and `b` are also on (via shared skill).  
- No other devices should be altered unless required by separate rules.  

**Constraints / Guardrails**  
- This skill delegates breakout group logic to the shared skill and does not override its requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  

**Output**  
- Device `x` is guaranteed to be **on** when `presentation` is true.  
- If `breakout_groups` is true, devices `a` and `b` are activated via the shared skill.
