

# Gift-Packing Skill for Instance GB11

## **Item Inclusion Conditions**  
Based on consistent patterns across historical records and observations:

- **a (Tea)**:  
  - **Required** when `courier: true` (R01, R07, R13, R14) or `first_order: true` and `member: true` (R20).  
  - **Uncertain** if required under other combinations (e.g., `birthday: true` alone).  

- **b (Cookies)**:  
  - **Required** when `courier: true` (R01, R07, R13), `first_order: true` (R19), or `member: true` and `first_order: true` (R20).  
  - **Uncertain** if required for `member: false` (R09).  

- **c (Birthday card)**:  
  - **Required** when `birthday: true` (R03, R10, R15, R17).  
  - **Excluded** when `birthday: false` (R01, R04).  

- **d (Tasting sample)**:  
  - **Required** when `first_order: false` (R01) or `first_order: true` (R19).  
  - **Uncertain** if required for other conditions (e.g., `member: true` alone).  

- **e (Decorative ribbon)**:  
  - **Required** when `gift_wrap: true` (R03, R08, R10, R15, R19).  
  - **Excluded** when `gift_wrap: false` (R01, R09).  

- **f (Extra cushioning pad)**:  
  - **Required** when `courier: true` (R01, R07, R13, R14).  
  - **Uncertain** if required for other conditions (e.g., `gift_wrap: true`).  

- **x (Brand sticker)**:  
  - **Excluded** when `gift_wrap: false` (R01, R17).  
  - **Uncertain** if required for `member: true` (R16).  

- **y (Coaster)**:  
  - **Excluded** when `birthday: false` and `first_order: true` (R19).  
  - **Uncertain** if required for other conditions (e.g., `courier: true`).  

---

## **Packing and Sealing Procedure**  

1. **Check Order Attributes**:  
   - Confirm values for `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.  

2. **Pack Required Items**:  
   - **Always include**:
     - `a`, `b`, and `f` **if** `courier: true`.  
     - `c` **if** `birthday: true`.  
     - `e` **if** `gift_wrap: true`.  
     - `d` **if** `first_order: true` or `first_order: false`.  
   - **Avoid**:
     - `x` **if** `gift_wrap: false`.  
     - `y` **if** `birthday: false` and `first_order: true`.  

3. **Seal the Box**:  
   - Only after all required items are packed **exactly once** (no duplicates).  
   - Ensure **no unneeded items** (e.g., `x`, `y`) are included.  

---

## **Unresolved Uncertainties**  

1. **Item `d` (Tasting sample)**:  
   - Its inclusion depends on `first_order` (both true and false cases observed), but no evidence confirms if it’s required for other attributes (e.g., `member: true`).  

2. **Item `a` (Tea)**:  
   - Required for `courier: true` and `first_order: true` with `member: true` (R20), but untested for `first_order: true` with `member: false`.  

3. **Item `y` (Coaster)**:  
   - No evidence confirms or rules out inclusion under any tested conditions (e.g., `courier: true` or `member: true`).  

4. **Item `x` (Brand sticker)**:  
   - Excluded when `gift_wrap: false` (R01, R17), but no evidence confirms if it’s required for `member: true`.  

---

## **Key Constraints from Historical Records**  
- **Task Failure**:  
  - Including unneeded items (e.g., `x` in R01, `y` in R19) results in `task_success: false`.  
  - Missing required items (e.g., `f` in R03) also causes failure.  

- **Reward Logic**:  
  - First successful pack of a required item earns 1 point.  
  - First pack of an unneeded item or extra copies earns 0.  

---

## **Example Application**  
**Order Profile**:  
- `birthday: false`  
- `member: true`  
- `first_order: false`  
- `gift_wrap: true`  
- `courier: true`  

**Packing Steps**:  
1. Pack `a`, `b`, `f` (courier: true).  
2. Pack `e` (gift_wrap: true).  
3. Pack `d` (first_order: false).  
4. Exclude `x` (gift_wrap: true → not excluded).  
5. Seal the box with `["a", "b", "f", "e", "d"]`.  

**Expected Outcome**:  
- `task_success: true` (all required items included, no unneeded items).  

---

**Note**: This skill is based on observed patterns and unresolved cases. Further data is needed to confirm rules for `d`, `a`, `x`, and `y`.