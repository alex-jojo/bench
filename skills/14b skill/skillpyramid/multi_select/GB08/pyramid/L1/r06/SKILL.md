---
name: multi-select-gb08-r06
description: |
  Provisional Gift-Packing Skill for Profile-11 with reuse for courier cushioning
---

### Provisional Gift-Packing Skill for Profile-11

**Item Inclusion Conditions**  
- **c (Birthday card)**: Always required when `birthday` is true.  
  *Evidence*: Trajectory R06 included item c when `birthday`:true. No conflicting examples.  
- **e (Decorative ribbon)**: Always required when `gift_wrap` is true.  
  *Evidence*: Trajectory R06 included item e when `gift_wrap`:true.  
- **d (Tasting sample)**: Possibly required when `gift_wrap` is true (tested here), but unconfirmed.  
  *Observation*: Trajectory R06 included item d when `gift_wrap`:true, but no rule is established with this single example.  
- **a (Tea)** and **b (Cookies)**: Uncertain applicability.  
  *Observation*: Both were packed in R06, but no attributes (member, first_order, courier) are definitively linked to their inclusion.  
- **f (Extra cushioning pad)**: Delegated to [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f].  
- **x (Brand sticker)**, **y (Coaster)**: No evidence of inclusion in this profile.  

**Procedure**  
1. Pack items **c** (if `birthday`:true) and **e** (if `gift_wrap`:true).  
2. Pack **d** (Tasting sample) if `gift_wrap`:true (untested possibility).  
3. Pack **a** (Tea) and **b** (Cookies) if other attributes (e.g., `member`, `first_order`) suggest relevance (uncertain).  
4. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f].  
5. Seal the box only when all required items are present.  

**Unresolved Uncertainty**  
- Cannot confirm whether `gift_wrap`:true mandates **d** (Tasting sample) or if its inclusion in R06 was coincidental.  
- No evidence rules out **a** or **b** in this profile, but their inclusion may depend on unobserved conditions.  

*Cited Trajectory*: R06 (successful outcome with `birthday`:true, `gift_wrap`:true).
