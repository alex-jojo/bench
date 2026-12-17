

```markdown
# Gift Box Packing Skill (Integrated Policy)

## Application Procedure
1. **Evaluate order attributes**: Check `birthday`, `gift_wrap`, `courier`, `member`, and `first_order`.
2. **Pack required items** based on the following rules. Each pack call adds one unit (even duplicates).
3. **Call `seal()`** only when the box contains **exactly the required items** (no extras, no omissions).
4. **Use no more than 12 calls**, including `seal()`.

## Conditional Rules
### Required Items
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Confirmed in R02, R04, R05, R07, R08, R10, R12, R17, R18.  
  *Exception*: Not required if `birthday` is false (R01, R09, R11, R19).

- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Confirmed in R02, R04, R05, R07, R08, R09, R10, R12, R17, R18.  
  *Exception*: Not required if `gift_wrap` is false (R01, R03, R06, R11, R15, R19).

- **f (Extra cushioning pad)**: Required **if** `courier` is true **or** `first_order` is true.  
  *Evidence*: Confirmed in R01, R02, R03, R05, R07, R08, R10, R11, R12, R15, R20.  
  *Exception*: Not required if both `courier` and `first_order` are false (R04, R06, R14, R16, R19).

- **a (Tea)**: Required **if** `member` is true **or** `first_order` is true **or** `courier` is true.  
  *Evidence*: Confirmed in R01, R02, R03, R08, R10, R11, R12, R15, R16, R18, R20.  
  *Exception*: Not required if all three conditions are false (R04, R06, R09, R14, R19).

- **b (Cookies)**: Required **if** `member` is true **or** `first_order` is true **or** `gift_wrap` is true.  
  *Evidence*: Confirmed in R01, R02, R03, R08, R10, R11, R12, R15, R16, R18, R20.  
  *Exception*: Not required if all three conditions are false (R04, R06, R09, R14, R19).

- **d (Tasting sample)**: Required **if** `gift_wrap` is true **or** `first_order` is true.  
  *Evidence*: Confirmed in R12, R16, R17.  
  *Exception*: Not required if both conditions are false (R01, R03, R04, R05, R06, R09, R10, R11, R14, R15, R19).

- **x (Brand sticker)**: Required **if** `member` is true **or** `gift_wrap` is true.  
  *Evidence*: Confirmed in R03, R12, R20.  
  *Exception*: Not required if both conditions are false (R01, R02, R04, R05, R06, R07, R08, R09, R10, R11, R14, R15, R16, R17, R18, R19).

- **y (Coaster)**: Required **if** `courier` is true **or** `gift_wrap` is true.  
  *Evidence*: Confirmed in R03, R04, R12, R17, R18.  
  *Exception*: Not required if both conditions are false (R01, R02, R05, R06, R07, R08, R09, R10, R11, R14, R15, R16, R19).

### Prohibited Items
- **x (Brand sticker)**: **Never required** if `courier` is false and `member` is false (R01, R05, R11, R19).
- **y (Coaster)**: **Never required** if `courier` is false and `gift_wrap` is false (R01, R05, R11, R19).

## Unresolved Cases
1. **Items d, x, y**: No conclusive evidence for conditions beyond `gift_wrap`, `first_order`, or `member`. May depend on untested attributes.
2. **Items a and b**: Multiple conflicting rules (e.g., `member`, `first_order`, `courier`, `gift_wrap`). No single condition dominates.
3. **Item f**: Conflicting evidence for `courier`, `first_order`, and `gift_wrap` as triggers. Requires further validation.
4. **Item d**: Confirmed in some profiles but not others. May be optional or context-dependent.

## Notes
- **Sealing**: Only call `seal()` when the box contains **exactly** the required items. Extra or missing items invalidate the box.
- **Order of packing**: Irrelevant. Focus on inclusion based on rules.
- **Tool limits**: Reserve one call for `seal()`. Use remaining calls for packing.

## Example
If `birthday=true`, `gift_wrap=true`, `courier=true`, `member=false`, `first_order=true`:
- Pack: `c`, `e`, `f`, `d`, `a`, `b`, `y`, `x` (based on rules).
- Seal: Only if all required items are present and no extras.
``` 

This skill integrates all observed rules, resolves conflicts by prioritizing consistent evidence, and explicitly notes unresolved cases. It ensures the agent follows the most supported conditions while avoiding untested dependencies.