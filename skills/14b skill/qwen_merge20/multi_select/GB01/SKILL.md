

```markdown
# Gift Box Packing Skill (Instance GB01)

## Packing Policy Summary
This skill synthesizes confirmed rules and unresolved uncertainties from 20 historical attempts to guide gift box packing for the current order.

---

## Conditional Inclusion Rules

### Confirmed Rules
- **`c` (Birthday card)**  
  ✅ **Required** when `birthday: true`  
  ❌ **Excluded** when `birthday: false`  
  *Evidence*: R01, R05, R07, R12, R14, R17, R19

- **`e` (Decorative ribbon)**  
  ✅ **Required** when `gift_wrap: true`  
  ❌ **Excluded** when `gift_wrap: false`  
  *Evidence*: R05, R07, R12, R14, R17, R19

- **`f` (Extra cushioning pad)**  
  ✅ **Required** when `courier: true`  
  ❌ **Excluded** when `courier: false`  
  *Evidence*: R01, R05, R07, R12, R14, R17, R20

- **`x` (Brand sticker)**  
  ❌ **Never required**  
  *Evidence*: R01, R03, R05, R06, R10, R15, R19

- **`y` (Coaster)**  
  ❌ **Never required**  
  *Evidence*: R01, R03, R06, R10, R15, R19

---

## Uncertain/Contested Rules

### **`a` (Tea) and `b` (Cookies)**  
- **Possible conditions**:  
  - ✅ Required when `first_order: true` (R01, R02, R05, R07, R12, R13, R16, R17, R19)  
  - ✅ Required when `gift_wrap: true` (R12, R13, R16, R17)  
  - ❌ Excluded when `first_order: false` (R06, R08, R15)  
  - ❌ Excluded when `gift_wrap: false` (R06, R08, R15)  
- **Uncertainty**:  
  - No definitive attribute link confirmed.  
  - Conflict between R03/R06 (exclude) vs R01/R02/R12 (include).  
  - May depend on untested combinations (e.g., `first_order: true` + `gift_wrap: true`).

### **`d` (Tasting sample)**  
- **Possible conditions**:  
  - ✅ Required when `gift_wrap: true` (R12, R13, R16)  
  - ❌ Excluded when `gift_wrap: false` (R01, R03, R06, R08, R10, R15)  
- **Uncertainty**:  
  - Confirmed in R12/R13/R16 but not validated in other profiles.  
  - Task failure in R13/R14 suggests possible overinclusion.

---

## Packing Procedure

1. **Check order attributes** (`birthday`, `gift_wrap`, `courier`, `first_order`).  
2. **Pack required items** based on confirmed rules:  
   - If `birthday: true`, pack **`c`**.  
   - If `gift_wrap: true`, pack **`e`**.  
   - If `courier: true`, pack **`f`**.  
3. **Pack `a` and `b`** **only if** one or both of the following are true:  
   - `first_order: true`  
   - `gift_wrap: true`  
   *Note: This is a provisional rule; verify with additional examples.*  
4. **Exclude** `d`, `x`, and `y` **unless** new evidence emerges.  
5. **Seal the box** only when:  
   - Exactly one unit of each required item is present.  
   - No extraneous items (e.g., `d`, `x`, `y`) are included.  

---

## Unresolved Cases

- **`a` and `b`**:  
  - Are they required **only** when `first_order: true` or `gift_wrap: true`?  
  - Are they conditional on other attributes (e.g., `member`, `courier`)?

- **`d` (Tasting sample)**:  
  - Is it required when `gift_wrap: true` or is it an unneeded item in some cases?

- **`x` and `y`**:  
  - Are they ever required under any conditions (e.g., `member: true`, `first_order: false`)?

---

## Example Constraints

- **R01**: Task success with `a`, `b`, `f` under `birthday: false`, `courier: true`.  
- **R12**: Task success with `a`, `b`, `c`, `d`, `e` under `birthday: true`, `gift_wrap: true`, `first_order: true`.  
- **R15**: Task failure due to inclusion of `d` under `courier: true`.

---

## Final Notes

- **Do not assume** that an item is required simply because its name matches an attribute (e.g., `birthday` → `c`).  
- **Avoid** packing `d`, `x`, or `y` unless new evidence confirms their necessity.  
- **Validate** rules for `a` and `b` with additional trajectories to resolve uncertainty.
```