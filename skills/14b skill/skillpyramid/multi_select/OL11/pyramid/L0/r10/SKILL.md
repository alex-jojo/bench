---
name: multi-select-ol11-r10
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** Exclude section `x` (referral code) when `support_requested` is true and `cross_city_move` is false.  

**Evidence:**  
- In trajectory **R10**, the work order had `support_requested: true` and `cross_city_move: false`. Section `x` was included, but its first write earned **0 reward**, indicating it was not required under these conditions.  
- The successful inclusion of other sections (a, b, c, d, f) with **1 reward** suggests they were required, while `x` was an extraneous addition.  

**Unresolved Alternatives:**  
- Section `x` might be required in cases where `cross_city_move` is true (e.g., relocation support is tied to a referral code for moving expenses). This case does not test that scenario.  
- The policy does not explicitly link `x` to any attribute, so its inclusion/exclusion may depend on untested conditions (e.g., `normally_remote` or `company_equipment`).  

**Applicability:**  
- This rule applies to instances where `support_requested` is true **and** `cross_city_move` is false.  
- It does not rule out `x` in other configurations (e.g., `cross_city_move: true`).  

**Citations:**  
- Trajectory **R10** (observation: `x` rewarded 0, others rewarded 1).  
- Policy: Sections are required based on up to two attributes; `x`’s exclusion here aligns with `support_requested` and `cross_city_move`.
