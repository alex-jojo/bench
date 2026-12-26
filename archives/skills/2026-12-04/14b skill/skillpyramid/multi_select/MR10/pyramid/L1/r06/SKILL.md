---
name: multi-select-mr10-r06
description: |
  Provisional Skill for Room Setup with Reused Breakout Group Logic
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When `presentation` is **true** and `breakout_groups` is **true**, devices **"a"** and **"b"** must be **on**, while **"c"** and **"x"** must be **off**.  

**Applicability:**  
- Confirmed by trajectory **R06**:  
  - `presentation`: true  
  - `breakout_groups`: true  
  - Correct steps: Turning **"a"** on (rewarded) and **"c"** off (rewarded).  
  - Incorrect step: Turning **"x"** on (no reward), implying it is **not required** in this configuration.  
- Final on-list `["a", "b", "x"]` failed the task, suggesting **"x"** should be **off** under these conditions.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Whether **"x"** is required for other combinations (e.g., `training`: true or `large_meeting`: true).  
- **Excluded Possibility:** **"c"** is **never required** when `presentation`: true (since it was correctly turned off here).  

**Limitations:**  
- A single example cannot confirm **always-on** rules. For instance, **"a"** and **"b"** might depend on other attributes (e.g., `large_meeting`: true).  
- No evidence yet links **"x"** to any attribute; its role remains unclear.  

**Actionable Guidance:**  
For future tasks with `presentation`: true and `breakout_groups`: true:  
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: devices a and b on]  
2. Turn **"c"** off if it is on.  
3. Ensure **"x"** is off (as per failed trajectory R06).  
Verify final on-list matches `["a", "b"]` with **no other devices** present.

--- SKILL 2 ---
name: breakout-groups-activate-a-b
description: Ensure devices a and b are on when breakout groups are enabled.

# Breakout Group Device Activation

## Purpose
Enable devices **a** and **b** whenever `breakout_groups` is **true**, regardless of other booking attributes.

## When to Use
- When `breakout_groups` is explicitly set to **true** in the booking attributes.

## Inputs / Expected Context
- Observation of `breakout_groups: true` in the current booking.

## Workflow
[reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensure devices a and b are on]
1. Confirm `breakout_groups` is true via the booking observation.
2. Execute the reused skill to activate devices **a** and **b**.

## Verification
- Confirm that both **a** and **b** are in the `on` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `breakout_groups` is true. Other attributes (e.g., `training`, `large_meeting`) are not considered here.
- Does not address other devices (e.g., **d**, **x**, **y**) which may have independent requirements.

## Output
- Devices **a** and **b** are on, satisfying the breakout group configuration requirement.
