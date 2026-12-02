---
name: multi-select-gb01-r10
description: |
  Provisional Skill for Gift Box Packing with Delegated Core Rules
---

### Provisional Skill for Gift Box Packing

#### Item Inclusion Conditions (Based on R10, a successful episode)
- **c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)**: Handled by [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c/e/f].  
- **a (Tea), b (Cookies)**: Included in this case, but no attribute-specific rule is confirmed.  
  *Observation*: Packed in R10, but no attribute directly ties them to inclusion.  
- **x (Brand sticker), y (Coaster), d (Tasting sample)**: Not included in R10.  
  *Observation*: No evidence of inclusion here, but untested for other conditions.

#### Packing Procedure
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c/e/f]
2. Pack **a (Tea)** and **b (Cookies)** based on unconfirmed profile-specific rules (requires further validation)
3. Seal with `seal()` only when all required items are present (no extras).  

#### Unresolved Uncertainties
- **a (Tea), b (Cookies)**: Their inclusion may depend on untested attributes (e.g., `member`, `first_order`) or be part of a default set.  
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: No evidence of inclusion in this episode; require further data to confirm rules.  

#### Notes
- A single episode cannot confirm universal rules (e.g., "always include a").  
- R10's success confirms the observed conditions for `c`, `e`, and `f` under the given order profile via the delegated core-packing-rules.
