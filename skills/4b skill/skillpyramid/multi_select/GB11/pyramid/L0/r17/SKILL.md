---
name: multi-select-gb11-r17
description: |
  Gift Packing Skill: Birthday Occasion
---

```markdown
# Gift Packing Skill: Birthday Occasion

## Applicability
- **c** (Birthday card): Required when `birthday` is true.  
- **b** (Cookies): Unresolved. May be required based on `birthday` and `gift_wrap`, but evidence from this trajectory does not confirm this.  
- **a** (Tea): Unresolved. May be required based on `birthday` and `first_order`, but evidence does not confirm this.  
- **d** (Tasting sample): Unresolved. May be required based on `birthday` and `courier`, but evidence does not confirm this.  
- **e** (Decorative ribbon): Never required.  
- **f** (Extra cushioning pad): Never required.  
- **x** (Brand sticker): Never required.  
- **y** (Coaster): Never required.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:  
   - **c** (Birthday card) is always required when `birthday` is true.  
   - **b**, **a**, and **d** are untested possibilities. No evidence confirms their inclusion based on the given attributes.  
2. **Seal** the box only when it contains exactly one unit of every required item and no other items.  

## Unresolved Uncertainty
- **b**, **a**, and **d** may be required under specific attribute combinations not confirmed by this trajectory.  
- The task_success of `false` in this episode suggests the sealed box may have been incomplete, but no specific evidence resolves the conditions for these items.  
- **e**, **f**, **x**, and **y** are explicitly not required in this case.  

## Cited Evidence
- **Trajectory R17**: The sealed box included **b**, **c**, **a**, and **d** but not **e**, **f**, **x**, or **y**. The `birthday` attribute was true, confirming **c** is required. No other items were confirmed by the policy rules.  
```
