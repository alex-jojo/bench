---
name: multi-select-gb11-r01
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required if `member` is true.  
  *Observed in R01 (member=true, included).*
- **b (Cookies)**: Required if `member` is true.  
  *Observed in R01 (member=true, included).*
- **d (Tasting sample)**: Required if `courier` is true.  
  *Observed in R01 (courier=true, included).*
- **f (Extra cushioning pad)**: Required if `courier` is true.  
  *Observed in R01 (courier=true, included).*
- **c (Birthday card)**: Required if `birthday` is true.  
  *Evidence rules out inclusion here (birthday=false, c not in final box).*
- **y (Coaster)**: No observed pattern.  
  *Unresolved uncertainty (not packed in R01, no attribute correlation).*

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, courier, birthday, member, first_order | provides: conditional item inclusion based on attributes]
2. **If `courier` is true**:
   - Pack `d` (Tasting sample)
3. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Cases
- **x (Brand sticker)**: Included in R01 despite `gift_wrap=false`, suggesting possible alternative conditions (e.g., `member=true` or `courier=true`).  
- **y (Coaster)**: No data to determine inclusion criteria.  
- **e (Decorative ribbon)**: Excluded when `gift_wrap=false`, confirming it is not required under this condition.  

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for core conditional logic
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Does not include items like `y` (Coaster) which are never required
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes
