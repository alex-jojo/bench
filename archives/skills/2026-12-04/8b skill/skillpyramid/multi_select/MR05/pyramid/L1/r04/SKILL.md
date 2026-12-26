---
name: multi-select-mr05-r04
description: |
  Skill: Device Configuration for Training, Large Meeting, and Breakout Groups
---

### Skill: Device Configuration for Training, Large Meeting, and Breakout Groups

**Supported Rules**  
For a booking with `training = true`, `large_meeting = true`, and `breakout_groups = true`, the following device states are required:  
- **Devices `a` and `b` must be turned on** (if initially off).  
- **Devices `f` and `y` must be turned off** (if initially on).  
- **Device `e` remains as its initial state** (on in this case).  

**Applicability**  
This rule applies specifically to bookings with all three attributes (`training`, `large_meeting`, `breakout_groups`) set to `true`. It is derived from the successful trajectory **R04**, where turning on `a` and `b`, and turning off `f` and `y`, led to a successful setup. Device `e` was left on, matching its initial state, which aligns with the policy's requirement to leave devices unchanged if already correct.  

**Unresolved Alternatives**  
- **Device `e`'s role**: While the evidence shows it was left on, its necessity could stem from other attributes (e.g., breakout groups) or untested factors.  
- **Device `c`/`d`**: Not addressed in this trajectory, so their required states remain unresolved.  

**Evidence**  
- **Inclusion**: Trajectory R04 confirms that turning on `a` and `b` (rewarded) and turning off `f` and `y` (rewarded) achieved success.  
- **Exclusion**: The initial state of `e` being on and remaining on (no reward for toggling) suggests it was already correct, ruling out the need to alter it.  
- **Untested Possibility**: The policy might require additional devices for breakout groups, but this trajectory does not provide evidence.  

**Limitations**  
This rule is specific to the combination of `training`, `large_meeting`, and `breakout_groups` being `true`. It does not generalize to other attribute combinations.

## Workflow
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
2. If `f` is on, turn it off.  
3. If `y` is on, turn it off.  
4. Confirm final states match the target configuration before calling `ready()`.  

## Verification  
- Final `on` list must include **a** and **b**, exclude **d** and **x**, and exclude **f** and **y**.  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), **x** (off), **f** (off), and **y** (off).  

## Constraints / Guardrails  
- **Dependent on**: `breakout_groups = true` and `training = true`, `large_meeting = true`.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).
