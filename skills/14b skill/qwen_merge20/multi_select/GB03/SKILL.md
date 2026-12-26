

# Gift Box Packing Policy (Synthesized Skill)

## Applicability Rules

### **Required Items by Attribute**
- **`c` (Birthday card):** Required **only when `birthday` is true**.  
  *Evidence:* Consistently required in successful cases (R01, R03, R05, R11, R17, R19). Task failure in R01 (birthday: true, missing `c`) confirms its necessity.
  
- **`e` (Decorative ribbon):** Required **only when `gift_wrap` is true**.  
  *Evidence:* Packed in R03 (gift_wrap: true), R14 (gift_wrap: true), R19 (gift_wrap: true). Task failure in R01 (gift_wrap: false, included `e`) confirms exclusion when `gift_wrap` is false.

- **`f` (Extra cushioning pad):** Required **only when `courier` is true**.  
  *Evidence:* Packed in R06 (courier: true), R08 (courier: true), R12 (courier: false, not included), R17 (courier: true). Task failure in R06 (courier: true, missing `f`) confirms necessity.

- **`a` (Tea) and `b` (Cookies):** Likely **always required**.  
  *Evidence:* First successful pack in R01, R02, R07, R10, R12, R14, R19 earned 1 point. No conflicting data. Task failure in R01 (included `d`, `e`, `y`) suggests these are baseline items.

- **`d` (Tasting sample):** Required **only when `first_order` is true**.  
  *Evidence:* Packed in R10 (first_order: true), R12 (first_order: true), R14 (first_order: true). Task failure in R01 (first_order: false, included `d`) confirms exclusion when `first_order` is false.

- **`x` (Brand sticker) and `y` (Coaster):** **Never required**.  
  *Evidence:* Packed in R01, R02, R07, R15, R19, R20 but earned 0 reward. Task failure in R01 (included `y`) confirms exclusion.

### **Unresolved Uncertainties**
- **`a` and `b`:** While always required in observed cases, no definitive rule ties them to specific attributes (e.g., `member`, `gift_wrap`). Further data is needed to confirm if their inclusion depends on other conditions.
- **`d`:** Observed in `first_order: true` cases, but no evidence rules out other conditions (e.g., `member: true`).
- **`e` and `f`:** Confirmed for `gift_wrap` and `courier` respectively, but no evidence confirms their inclusion when these attributes are false.
- **`x` and `y`:** No evidence confirms inclusion in any scenario, but a single example cannot rule out rare exceptions.

---

## Packing and Sealing Procedure

1. **Initialize the box:** Start with an empty box.
2. **Pack required items based on attributes:**
   - Always pack **`a` (Tea)** and **`b` (Cookies)**.
   - Pack **`c` (Birthday card)** if `birthday` is true.
   - Pack **`e` (Decorative ribbon)** if `gift_wrap` is true.
   - Pack **`f` (Extra cushioning pad)** if `courier` is true.
   - Pack **`d` (Tasting sample)** if `first_order` is true.
3. **Avoid packing unneeded items:**
   - Never include **`x` (Brand sticker)** or **`y` (Coaster)**.
   - Exclude **`d`** when `first_order` is false.
   - Exclude **`e`** when `gift_wrap` is false.
   - Exclude **`f`** when `courier` is false.
4. **Seal the box:** Call `seal()` **only** when the box contains **exactly one unit** of each required item and **no extras**. Ensure the box matches the required items based on the current order attributes.

---

## Example Trajectories

- **Successful Case (R19):**  
  `birthday: true`, `gift_wrap: true`, `courier: true`, `first_order: false`  
  **Packed:** `a`, `b`, `c`, `d`, `e`, `f`  
  **Sealed:** ✅ Task success.

- **Failed Case (R01):**  
  `birthday: true`, `gift_wrap: false`, `courier: false`, `first_order: false`  
  **Packed:** `a`, `b`, `d`, `e`, `y`  
  **Sealed:** ❌ Task failed due to unneeded `d`, `e`, `y` and missing `c`.

---

## Notes

- **Reward System:** The first successful pack of a required item earns 1 point. Unneeded items or extra copies earn 0. Sealing with an incorrect box may still earn partial credit but results in `task_success: false`.
- **Order of Packing:** Unrestricted. Focus on presence/absence of required items, not packing order.
- **Reserve One Call:** Always reserve one final call for `seal()` to ensure the box is complete.

This skill synthesizes consistent rules from 20 source cases and accounts for unresolved uncertainties. Apply it to new tasks with the current order attributes and reference material.