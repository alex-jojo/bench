

```markdown
# Gift Box Packing Skill (Unified Policy)

## Applicability Rules
- **a (Tea):** Required if `member` is true **or** `first_order` is true.  
- **b (Cookies):** Required if `member` is true **or** `first_order` is true.  
- **c (Birthday card):** Required **only if** `birthday` is true.  
- **d (Tasting sample):** Required **if** `courier` is true **or** `gift_wrap` is true (untested).  
- **e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required **if** `courier` is true.  
- **x (Brand sticker):** Required **if** `member` is true (untested).  
- **y (Coaster):** Never required (no evidence in observed cases).  

## Packing & Sealing Procedure
1. **Pack `e` (Decorative ribbon)** if `gift_wrap` is true.  
2. **Pack `f` (Extra cushioning pad)** if `courier` is true.  
3. **Pack `a` (Tea)** if `member` or `first_order` is true.  
4. **Pack `b` (Cookies)** if `member` or `first_order` is true.  
5. **Pack `c` (Birthday card)** **only if** `birthday` is true.  
6. **Avoid packing `d`, `x`, or `y`** unless explicitly required by untested conditions.  
7. **Call `seal()`** only when the box contains **exactly** the required items (no extras, no omissions).  

## Resolved Constraints
- **Items `d`, `x`, `y`**: No confirmed rules; their inclusion depends on untested attributes.  
- **Items `a` and `b`**: Always required for `member` or `first_order`, but may also depend on other attributes (e.g., `gift_wrap`) if untested.  
- **Item `c`**: Confirmed as required for `birthday` = true; excluded when `birthday` = false.  

## Unresolved Uncertainty
- **Item `d`**: May be required for `gift_wrap` or `courier`, but no conclusive evidence.  
- **Item `x`**: May be required for `member`, but no confirmed examples.  
- **Item `y`**: Always excluded in observed cases; could be required for untested conditions.  
- **Item `a`/`b`**: Could depend on `gift_wrap` or other attributes (e.g., `courier`) in addition to `member`/`first_order`.  

## Cited Evidence
- **R03**: `first_order`=true, `courier`=true → included `a`, `b`, `f`; excluded `c`, `e`, `d`, `x`, `y`.  
- **R06**: `birthday`=true, `gift_wrap`=true, `courier`=true → included `c`, `e`, `f`; excluded `a`, `b`, `d`, `x`, `y`.  
- **R18**: `birthday`=true, `first_order`=true, `member`=true, `courier`=true → included `a`, `b`, `c`, `f`; excluded `d`, `e`, `x`, `y`.  

## Notes
- **Conflicts**: Rules for `a`/`b` may depend on multiple attributes (e.g., `member`, `first_order`, `gift_wrap`).  
- **Edge Cases**: Items like `d`, `x`, and `y` may require additional conditions not observed in current data.  
- **Sealing**: Ensure no extra items are packed before sealing. The final box must match the exact required items.  
```