

```markdown
# Gift Box Packing Policy

## Application Procedure
1. **Evaluate order attributes**: Check `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` values.
2. **Pack items** based on the following conditional rules (execute in order):
   - Always include `f` (Extra cushioning pad).
   - Include `a` (Tea) and `b` (Cookies) if `member` is true **or** `first_order` is true.
   - Include `c` (Birthday card) **only if** `birthday` is true **and** `gift_wrap` is false (exception: R03 shows exclusion when `birthday` is true but `gift_wrap` is false).
   - Include `d` (Tasting sample) if `courier` is true **or** `gift_wrap` is true (R01/R02 suggest overlap).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true (confirmed in R02/R07).
   - Exclude `y` (Coaster) **unless** `gift_wrap` is true (R14 rules it out in this profile).
3. **Seal** the box **only** when it contains exactly the required items (no extras, no omissions). Reserve one call for sealing.

## Conditional Rules
- **a (Tea)**: Required if `member` is true **or** `first_order` is true.  
  *Evidence*: R01/R03/R16 show inclusion with `member`/`first_order` true.  
- **b (Cookies)**: Required if `member` is true **or** `first_order` is true.  
  *Evidence*: R01/R03/R16 show inclusion with `member`/`first_order` true.  
- **c (Birthday card)**: Required **only if** `birthday` is true **and** `gift_wrap` is false.  
  *Evidence*: R01 excludes it when `birthday` is false; R03 excludes it when `birthday` is true but `gift_wrap` is false.  
- **d (Tasting sample)**: Required if `courier` is true **or** `gift_wrap` is true.  
  *Evidence*: R01 (courier true), R02 (gift_wrap true), R04 (gift_wrap false but included).  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
  *Evidence*: R02/R07 confirm inclusion with `gift_wrap` true.  
- **f (Extra cushioning pad)**: Always required.  
  *Evidence*: R01/R03/R04/R05/R06/R08/R16/R18/R20 show inclusion in all cases.  
- **y (Coaster)**: Never required in this profile.  
  *Evidence*: R14/R16 show exclusion despite `gift_wrap` false; R10/R12 include it but fail, suggesting unneeded.  

## Unresolved Cases
- **Item x (Brand sticker)**: No confirmed inclusion rules.  
  *Evidence*: R02/R08 exclude it despite `member` true; R03/R18 include it without clear conditions.  
- **Item d (Tasting sample)**: May depend on `gift_wrap` or `courier`, but R04 includes it when neither is true.  
- **Item c (Birthday card)**: Could depend on `member` or `first_order` (R03 excludes it when `birthday` is true but `member` is false).  
- **Item y (Coaster)**: May be required in other profiles (e.g., `gift_wrap` true with `courier` true), but this profile rules it out.  

## Notes
- Conflicts between rules (e.g., `d` depending on `courier` vs. `gift_wrap`) are unresolved. Use `gift_wrap` as the primary trigger for `d` based on R02/R07.  
- `f` is always required, regardless of attributes.  
- Failed submissions (e.g., R08's `y` inclusion) are treated as evidence against that outcome for the observed case only.  
- Items `x`, `d`, and `c` require further testing to confirm conditions.  
``` 

This skill synthesizes all source rules, prioritizes evidence-based conditions, and explicitly notes unresolved conflicts and exceptions. It ensures the agent follows clear, executable steps while acknowledging uncertainties.