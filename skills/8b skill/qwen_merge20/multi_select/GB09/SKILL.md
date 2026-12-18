

```markdown
# Gift Box Packing Skill (Unified Policy)

## Applicability Rules
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Required if `birthday` is true.  
- **d (Tasting sample):** Required if `first_order` is true **or** `gift_wrap` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true **or** `gift_wrap` is true.  
- **y (Coaster):** Required if `gift_wrap` is true.  
- **x (Brand sticker):** Required if `member` is true.  

## Packing & Sealing Procedure
1. **Pack required items** in any order based on the above conditions.  
2. **Call `seal()`** only when the box contains exactly the required items (no extras, no omissions).  

## Unresolved Uncertainty
- **Item d (Tasting sample):** May depend on unobserved attributes (e.g., `member`, `courier`) if `first_order` or `gift_wrap` conditions are not met.  
- **Item f (Extra cushioning pad):** Conflicting evidence in R09 (included when `courier` is false) suggests potential dependency on untested attributes.  
- **Item x (Brand sticker):** No evidence confirms exclusion rules for non-member profiles.  
- **Item e (Decorative ribbon):** R04’s failed task included `e` when `gift_wrap` is false, but this may reflect an error or untested rule.  

## Cited Evidence
- **R01:** `courier`: true → `f` required; `b` always included.  
- **R03:** `birthday`: true → `c` required; `gift_wrap`: true → `f` required.  
- **R05:** `gift_wrap`: true → `e`, `y`, `f` required; `b` always included.  
- **R10:** `birthday`: true, `gift_wrap`: true → `c`, `d`, `e`, `f` required.  
- **R15:** `first_order`: true → `a`, `b` required; `courier`: true → `d`, `f` required.  
- **R16:** `gift_wrap`: true → `f`, `y` required; `first_order`: true → `a`, `b` required.  

## Notes
- **Always exclude:** `c`, `e`, `x`, `y` when `gift_wrap` is false unless explicitly required by other conditions.  
- **Avoid packing:** Items not listed in applicability rules to prevent unnecessary units.  
- **Sealing:** Only call `seal()` after confirming all required items are included and no extras are present.  
```