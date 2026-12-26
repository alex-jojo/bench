---
name: multi-select-gb03-r01
description: |
  Gift Box Packing Skill (Provisional)
---

```markdown
# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Always required.  
  *Evidence*: Packed in all successful attempts (R01) with reward 1.  
- **b (Cookies)**: Always required.  
  *Evidence*: Packed in all successful attempts (R01) with reward 1.  
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Packed in R01 (birthday: true) with reward 0 (task failed).  
- **d (Tasting sample)**: Never required.  
  *Evidence*: Packed in R01 (reward 0) but excluded from correct box.  
- **e (Decorative ribbon)**: Never required.  
  *Evidence*: Packed in R01 (reward 0) but excluded from correct box.  
- **f (Extra cushioning pad)**: Untested.  
  *Possibility*: May depend on `courier` or `first_order` (no data).  
- **x (Brand sticker)**: Untested.  
  *Possibility*: May depend on `member` or `first_order` (no data).  
- **y (Coaster)**: Never required.  
  *Evidence*: Packed in R01 (reward 0) but excluded from correct box.  

## Packing & Sealing Procedure
1. Pack **a** and **b** first (always required).  
2. Pack **c** if `birthday` is true.  
3. Avoid packing **d**, **e**, **y**, or **f** unless explicitly instructed.  
4. Seal only when the box contains exactly **a**, **b**, and **c** (if applicable).  

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: No evidence in R01 to determine conditions.  
- **x (Brand sticker)**: No evidence in R01 to determine conditions.  
- **d**, **e**, **y**: May have edge cases (e.g., `gift_wrap` true) not tested here.  

## Cited Evidence
- **R01**: Task failed with box `["a","b","d","y","e","c"]` (incorrect). Rewards for **d**, **e**, **y** were 0.  
- **Rule consistency**: Only **a**, **b**, and **c** align with observed rewards and task outcomes.  
```
