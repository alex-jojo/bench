---
name: multi-select-gb01-r12
description: |
  Provisional Gift-Packing Skill (Instance: profile-15) with core delegation
---

### Provisional Gift-Packing Skill (Instance: profile-15)

#### Item Inclusion Conditions
- **c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)**: Handled by [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c, e, f]

- **d (Tasting sample)**: Present when `gift_wrap: true` and `courier: false`.  
  *Observation*: Included in R12 with `gift_wrap: true` and `courier: false`.  
  *Uncertainty*: Not tested for other combinations (e.g., `courier: true`).  

- **a (Tea)**: Present when `member: true` and `first_order: true`.  
  *Observation*: Included in R12 with `member: true` and `first_order: true`.  
  *Uncertainty*: Not tested for other membership or order status combinations.  

- **b (Cookies)**: Present when `member: true` and `first_order: true`.  
  *Observation*: Included in R12 with `member: true` and `first_order: true`.  
  *Uncertainty*: No evidence for exclusion when `first_order: false` (untested).  

- **x (Brand sticker), y (Coaster)**: Not included in R12.  
  *Observation*: No evidence of inclusion in this profile.  
  *Uncertainty*: Not ruled out entirely; may depend on untested attributes.  

#### Packing and Sealing Procedure
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c, e, f]
2. Pack additional items based on profile-specific rules (d, a, b) 
3. Seal the box only when all required items are present and no extras are added.  
4. Use `seal()` as the final call after confirming the box matches the inclusion rules.  

#### Unresolved Uncertainty
- No failed attempts in this profile to compare differences.  
- All inclusion conditions are provisional and require testing with other order attributes.  
- Alternative explanations (e.g., interactions between multiple attributes) remain untested.  

*Cited Trajectory*: R12 (successful seal with `birthday: true`, `gift_wrap: true`, `member: true`, `first_order: true`, `courier: false`).
