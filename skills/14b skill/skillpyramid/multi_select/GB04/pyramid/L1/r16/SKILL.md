---
name: multi-select-gb04-r16
description: |
  Provisional Gift-Packing Skill (Instance: profile-23) with birthday card inclusion via reuse
---

### Provisional Gift-Packing Skill (Instance: profile-23)

#### Item Inclusion Conditions (Based on R16, task_success=True)
- **a (Tea)**: Included when `first_order` is true (observed in R16). Uncertain if required by other attributes.
- **b (Cookies)**: Included when `first_order` is true (observed in R16). Uncertain if required by other attributes.
- **d (Tasting sample)**: Included when `courier` is true (observed in R16). Uncertain if required by other attributes.
- **c (Birthday card)**: [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: conditional inclusion of item c]
- **e (Decorative ribbon)**: Not included. No evidence of inclusion rules for this item in this profile.
- **f (Extra cushioning pad)**: Not included. No evidence of inclusion rules for this item in this profile.
- **x (Brand sticker)**: Not included. No evidence of inclusion rules for this item in this profile.
- **y (Coaster)**: Not included. No evidence of inclusion rules for this item in this profile.

#### Packing Procedure
1. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: conditional inclusion of item c]
2. Pack `b (Cookies)` first (rewarded in R16-step-1).  
3. Pack `a (Tea)` next (rewarded in R16-step-2).  
4. Pack `d (Tasting sample)` last (rewarded in R16-step-3).  
5. Seal the box immediately after adding all required items (R16-step-4).  

#### Unresolved Uncertainties
- **No evidence** for exclusion of `d (Tasting sample)` when `courier` is false.  
- **No evidence** for inclusion/exclusion of `e`, `f`, `x`, or `y` in this profile.  

#### Constraints from R16
- A successful box for this profile must contain **exactly one unit each of a, b, d** and **item c if `birthday` is true**.  
- Omitting `a`, `b`, or `d` would result in an incorrect box (evidence rules out this possibility).  
- The inclusion of `c` is now explicitly governed by the `include-birthday-card-when-birthday-true` skill.  

> Note: This skill applies only to the observed profile (`first_order=true`, `birthday=true`, `courier=true`). Generalization requires testing across other order attributes.
