---
name: multi-select-gb08-r03
description: |
  Provisional Skill: Gift Box Packing Policy with Reuse
---

### Provisional Skill: Gift Box Packing Policy with Reuse

#### Applicability Rules
- **a (Tea)**: Required when `first_order` is **true**.  
  - *Evidence*: First successful pack of `a` earned 1 point in R03 (step 3), indicating it was required for this profile (`first_order: true`).  
- **b (Cookies)**: Required when `first_order` is **true**.  
  - *Evidence*: First successful pack of `b` earned 1 point in R03 (step 5), confirming it was required for this profile.  
- **c (Birthday card)**: Not required here (`birthday: false`).  
  - *Evidence*: No reward or mention of `c` in R03, and `birthday` was false.  
- **d (Tasting sample)**: No evidence of inclusion or exclusion.  
- **e (Decorative ribbon)**: Not required here (`gift_wrap: false`).  
  - *Evidence*: Packed in R03 (step 6) but no reward, suggesting it was unneeded.  
- **f (Extra cushioning pad)**: [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f when courier delivery is requested]  
- **x (Brand sticker)**: Not required here (`member: true` but no reward).  
  - *Evidence*: Packed in R03 (step 1) but no reward, suggesting it was unneeded despite `member: true`.  
- **y (Coaster)**: Not required here (`gift_wrap: false`).  
  - *Evidence*: Packed in R03 (step 4) but no reward, indicating it was unneeded.  

#### Packing and Sealing Procedure
1. **Pack required items**: Add exactly one unit of `a` (Tea) and `b` (Cookies) when `first_order` is true.  
2. **Delegate to reuse skill**: [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f when courier delivery is requested]  
3. **Avoid unneeded items**: Do not pack `c`, `d`, `e`, `x`, or `y` unless additional conditions (not observed here) apply.  
4. **Seal the box**: Use `seal()` only when the box contains exactly `a` and `b` (no duplicates or extras), and item f if courier: true.  

#### Unresolved Uncertainty
- **Member-specific items**: `x` (Brand sticker) was packed in R03 (`member: true`) but not rewarded. This may indicate a rule for members, but the evidence here is inconclusive.  

#### Cited Trajectory
- **R03**: Task profile `first_order: true`, sealed box included `a`, `b`, but also `x`, `f`, `y`, `e` (task_success: false). Rewards confirmed `a` and `b` as required.  

This skill is provisional and applies only to the observed conditions. Further examples are needed to confirm rules for `member` and other attributes.
