

```markdown
# Gift Box Packing Skill (Unified Policy)

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true **or** `gift_wrap` is true.  
- **b (Cookies)**: Required if `first_order` is true **or** `gift_wrap` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: **Never required**.  
- **y (Coaster)**: **Unresolved**; may depend on unobserved conditions (e.g., `courier` or `member`).  

## Packing & Sealing Procedure
1. **Check attributes**: Confirm `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.  
2. **Pack required items**:  
   - If `birthday` is true, pack `c`.  
   - If `gift_wrap` is true, pack `d`, `e`, and `f`.  
   - If `first_order` is true, pack `a` and `b`.  
   - If `member` is true, pack `a` and `b` (unconfirmed necessity).  
   - If `courier` is true, pack `a` and `b` (unconfirmed necessity).  
3. **Avoid packing**: Never pack `x`.  
4. **Seal** the box **only** when it contains exactly the required items (no extras, no omissions).  

## Unresolved Uncertainty
- **y (Coaster)**: No evidence confirms or denies its inclusion under any conditions.  
- **a** and **b**: May be required for `courier` or `member` (untested).  
- **d** (Tasting sample): Confirmed for `gift_wrap` but excluded in R19 (task failure), suggesting possible exceptions.  
- **f** (Extra cushioning pad): Confirmed for `gift_wrap` but excluded in R19, implying possible exceptions.  

## Evidence Summary
- **R01–R20**: Consistent rules for `c`, `d`, `e`, and `f` under `gift_wrap` and `birthday`.  
- **a** and **b**: Most frequently tied to `first_order` or `gift_wrap`, but exceptions exist (e.g., R06, R19).  
- **x**: Never required in any trajectory.  
- **y**: No confirmed inclusion or exclusion.  

## Notes
- The policy prioritizes `gift_wrap` and `birthday` as primary triggers.  
- `first_order`, `member`, and `courier` may influence `a`, `b`, and `d`/`f` under untested conditions.  
- Task failures (e.g., R19) highlight the need to exclude unneeded items (e.g., `f`) and ensure `c` is included for birthdays.  
```