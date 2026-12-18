---
name: multi-select-gb03-r09
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

#### Applicability Rules
- **a (Tea):** Required if `member` is true.  
  *Evidence:* In R09, `member` was true, and `a` was packed (rewarded).  
- **b (Cookies):** Required if `first_order` is true.  
  *Evidence:* In R09, `first_order` was true, and `b` was packed (rewarded).  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
  *Evidence:* In R09, `gift_wrap` was true, but `e` was **not** packed (task failed due to missing `e` and inclusion of `y`).  
- **f (Extra cushioning pad):** Required if `courier` is true.  
  *Evidence:* In R09, `courier` was true, and `f` was packed (rewarded).  
- **d (Tasting sample):** Untested.  
  *Uncertainty:* Packed in R09 (rewarded), but the final box was incorrect. Could be an alternative or error.  
- **y (Coaster):** Never required.  
  *Evidence:* Packed in R09 (reward 0), indicating it was unneeded.  
- **c (Birthday card):** Never required.  
  *Evidence:* `birthday` was false, and `c` was not packed.  
- **x (Brand sticker):** Never required.  
  *Evidence:* Not packed in R09 or any other recorded episodes.  

#### Packing and Sealing Procedure
1. Pack `a` if `member` is true.  
2. Pack `b` if `first_order` is true.  
3. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: e and f inclusion]  
4. Avoid packing `y`, `c`, or `x` unless explicitly required (no evidence supports their inclusion).  
5. Seal only when the box contains exactly the required items (no extras or omissions).  

#### Unresolved Uncertainty
- **Item `d`:** Packed in R09 (rewarded) but not confirmed as required. Could be an alternative or error.  
- **Item `e`:** Missing in R09’s final box, leading to task failure, but no other episodes to validate its necessity.  

#### Cited Evidence
- **R09:** Task failure due to missing `e` (required for `gift_wrap`) and inclusion of `y` (unneeded).  
- **Reward logic:** `a`, `b`, `f` were rewarded, while `y` was not.

## Inputs / Expected Context
- `member` (boolean)  
- `first_order` (boolean)  
- `gift_wrap` (boolean)  
- `courier` (boolean)  

## Verification
- Confirm `a` is present when `member` is true  
- Confirm `b` is present when `first_order` is true  
- Confirm `e` and `f` are included via conditional-include-e-f logic  
- Ensure no other items are included  

## Constraints / Guardrails
- Delegates e/f inclusion to conditional-include-e-f  
- Does not override other item rules  
- Requires explicit attribute checks for e/f  
- Only handles a, b, e, f, y, c, x, d as defined
