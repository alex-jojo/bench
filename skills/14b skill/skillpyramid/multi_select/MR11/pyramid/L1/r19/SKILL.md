---
name: multi-select-mr11-r19
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

### Provisional Skill for Room Setup with Breakout Group Delegation

**Supported Rule:**  
When `training` is **true** and `breakout_groups` is **true**, delegate device configuration to [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]. This aligns with the observed actions in trajectory **R19**, where these adjustments were made under the same booking conditions (`training: true`, `breakout_groups: true`).

**Applicability:**  
This rule applies to scenarios with both training sessions and breakout groups. The breakout group configuration (a/b/f on, d/x/y off) is now handled by the shared skill, while this skill retains responsibility for training-specific logic not covered by the breakout configuration.

**Unresolved Cases:**  
- **Device d, f, x**: Their states (all on in the final setup) are not explicitly tied to the observed attributes. No evidence rules out their necessity or redundancy in this context.  
- **Remote attendees and large meetings**: While `remote_attendees` and `large_meeting` are both **true** in R19, no specific device adjustments were made to address these factors. Alternative explanations (e.g., d/f/x being required for large meetings) remain plausible but untested.  

**Excluded Possibilities:**  
- The setup in **R19** does **not** support a rule requiring **y** to be **on** under these conditions, as it was explicitly turned off and the task still failed.  
- No evidence suggests **a** or **b** should be **off** when `training` and `breakout_groups` are **true**.  

**Caveats:**  
A single example cannot establish universal rules. This skill is provisional and should be tested against other episodes with overlapping attributes to confirm consistency. The breakout group configuration is now externalized to ensure consistency across skills.

--- SKILL 2 ---
name: breakout-group-device-configuration
description: Configure devices for breakout groups by toggling specific switches.

# Breakout Group Device Configuration

## Purpose
Ensure devices a, b, and f are on while d, x, and y are off when breakout_groups is true.

## When to Use
Triggered when the booking attribute `breakout_groups` is set to true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attribute `breakout_groups` is true

## Workflow
1. Turn on devices **a**, **b**, and **f** if they are not already on.
2. Turn off devices **d**, **x**, and **y** if they are not already off.
3. Confirm all required devices are in their target states.

## Verification
- Devices **a**, **b**, and **f** must be on.
- Devices **d**, **x**, and **y** must be off.
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This configuration applies **only** when `breakout_groups` is true.
- Other attributes (e.g., `training`, `large_meeting`) may require additional device adjustments, which are handled in separate skills.

## Output
- Final on-list containing **a**, **b**, **f** and excluding **d**, **x**, **y**.
