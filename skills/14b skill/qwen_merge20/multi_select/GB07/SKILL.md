

# Gift Box Packing Policy (Instance-Specific)

## Applicability Rules (Confirmed and Uncertain)

### **Confirmed Inclusions**
- **c (Birthday card):** Required when `birthday` is **true** (R06, R12, R15, R18).  
- **e (Decorative ribbon):** Required when `gift_wrap` is **true** (R02, R06, R07, R13, R20).  
- **f (Extra cushioning pad):** Required when `courier` is **true** (R01, R05, R06, R11, R16, R18).  
- **a (Tea), b (Cookies):** Required when `first_order` is **true** (R03, R07, R08, R10, R11, R14, R19).  

### **Uncertain Inclusions**
- **d (Tasting sample):** No consistent rule. Included in R01 (non-first order), excluded in R05 (gift_wrap: false), and unrewarded in R19.  
- **x (Brand sticker), y (Coaster):** No evidence of inclusion in any profile.  
- **a (Tea), b (Cookies):** May be conditionally required for `member` or `first_order` (R08, R14, R19), but not universally confirmed.  

### **Exclusions**
- **c (Birthday card):** Not required when `birthday` is **false** (R01, R04, R08, R13).  
- **e (Decorative ribbon):** Not required when `gift_wrap` is **false** (R04, R15).  
- **f (Extra cushioning pad):** Not required when `courier` is **false** (R04, R15).  

---

## Packing and Sealing Procedure

1. **Check Order Attributes:**  
   - Use the current order slip to determine `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.  

2. **Pack Required Items:**  
   - **Always pack** these items if their condition is met:  
     - `c` (Birthday card) if `birthday` is true.  
     - `e` (Decorative ribbon) if `gift_wrap` is true.  
     - `f` (Extra cushioning pad) if `courier` is true.  
     - `a` (Tea) and `b` (Cookies) if `first_order` is true.  
   - **Do not pack** `c`, `e`, or `f` if their corresponding condition is false.  

3. **Avoid Unneeded Items:**  
   - Do not pack `d`, `x`, or `y` (no evidence of requirement).  
   - Avoid duplicates (e.g., extra `a`, `b`, etc.).  

4. **Seal the Box:**  
   - Call `seal()` **only** when the box contains **exactly one unit of each required item** (as per the above rules) and **no unneeded items**.  

---

## Unresolved Uncertainties

1. **a (Tea) and b (Cookies):**  
   - Required for `first_order` = true (R03, R08, R11), but no evidence confirms they are required for `member` = true or other conditions.  

2. **d (Tasting sample):**  
   - Included in R01 (non-first order) but excluded in R05 (gift_wrap: false). No clear rule.  

3. **x (Brand sticker) and y (Coaster):**  
   - No evidence of inclusion in any profile. May be required for `member` = true or other untested conditions.  

4. **Conflicts in R01, R05, R19:**  
   - R01 included `d` (non-first order), but R05 excluded it (gift_wrap: false). R19 packed `d` but it was unrewarded.  

---

## Cited Evidence

- **R01:** `[f, a, b, d]` under `courier: true`, `first_order: false` → `task_success: true`.  
- **R02:** `c` (birthday: true), `e` (gift_wrap: true) → `task_success: true`.  
- **R03:** `a, b, f` under `first_order: true`, `courier: true` → `task_success: true`.  
- **R05:** Excluded `d` (gift_wrap: false) → `task_success: false`.  
- **R06:** Included `a, c, d, e, f` (birthday: true, gift_wrap: true, courier: true) → `task_success: false`.  
- **R08:** Included `a, b, y` (first_order: true) → `task_success: false`.  
- **R12:** Excluded `c` (birthday: true) → `task_success: false`.  
- **R19:** Included `a, b, d, e, f, y` (first_order: true) → `task_success: false`.  

> **Note:** This skill is based on observed patterns but may require refinement with additional data.