---
name: multi-select-mr12-r15
description: |
  Skill: Device Requirements for Training with Breakout Groups and No Presentation
---

### Skill: Device Requirements for Training with Breakout Groups and No Presentation

**Supported Rules:**  
- **Main lighting (a)** is always required for any room setup.  
- **Door occupancy sign (b)** is required when the group is large (as per the initial request).  
- **Shared whiteboard link (f)** is required for breakout groups.  

**Applicability:**  
These rules apply to training sessions without a presentation, where all attendees are in person and breakout groups are planned.  

**Unresolved Alternatives:**  
- **Projector (c)** and **Lectern amplification (e)** were enabled but not rewarded, suggesting they are **not required** in this context. However, training sessions might sometimes require these devices for materials or audio, but the evidence here rules out their necessity.  
- **Background music (x)** and **Decorative lights (y)** are not mentioned in the request and are not enabled, so their status remains unresolved.  

**Evidence:**  
- The trajectory enabled **f** (whiteboard link) and received a reward, confirming its necessity for breakout groups.  
- **a** (lighting) and **b** (door sign) were rewarded, aligning with the large group and room readiness.  
- **c** and **e** were enabled but did not earn rewards, indicating they are **not required** here.  
- The final failure suggests the on-list included unnecessary devices (c, e), confirming their exclusion.  

**Trajectory Reference:**  
- Step 1: [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)] (rewarded).  
- Step 2: Enable **Door occupancy sign (b)** when group is large.  
- Step 3: Enable **Main lighting (a)** always.  
- Step 4: Verify final on-list excludes unnecessary devices (c, e).  

**Inputs / Expected Context**  
- `breakout_groups` = true  
- `large_meeting` = true (for door occupancy sign)  
- No conflicting attribute overrides  

**Workflow:**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  
2. Enable **Door occupancy sign (b)** when group is large.  
3. Enable **Main lighting (a)** always.  
4. Verify final on-list excludes unnecessary devices (c, e).  

**Verification**  
Confirm "f" is included in the `on` array after calling `ready()`, and "c", "e" are excluded.  

**Constraints / Guardrails**  
- Relies on `shared-whiteboard-link-for-breakout-groups` for f activation.  
- Only activates when `breakout_groups` is true.  
- Excludes projector (c) and lectern amplification (e) unless explicitly required.  
- Does not apply to scenarios without breakout groups.
