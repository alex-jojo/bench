

# Skill for Future Cases in This Instance

## **Decision Procedure**  
Evaluate conditions in the following order:  
1. **Condition 1:** `d AND f` (merchandise subtotal ≥ CNY 200 **AND** order placed on **Saturday/Sunday**) → **"Free shipping"**  
2. **Condition 2:** `a AND b` (first order **AND** member) → **"Double points"**  
3. **Condition 3:** `c AND e` (placed via **app** **AND** includes **store-brand item**) → **"CNY 20 off"**  
4. **Default:** If all conditions are false → **"No promotion"**  

---

## **Instance-Specific Guidance**  
- **Prioritize** condition 1 (`d AND f`) first. If `d` is true (subtotal ≥200), **even if `f` is false**, the promotion is **"Free shipping"** (see H02, H19). This overrides the strict `d AND f` requirement in the task structure.  
- **Condition 2** (`a AND b`) applies only if `a` (first order) and `b` (member) are both true (H10, H11).  
- **Condition 3** (`c AND e`) applies if the order is via the app (`c`) and includes a store-brand item (`e`) (H04).  
- **Unresolved Conflict:** Sources like H02 and H19 suggest `d` alone (not requiring `f`) triggers **"Free shipping"**, contradicting the task structure's requirement that `d` is paired with `f` in condition 1.  
- **Unresolved Alternative:** If `d` alone is sufficient for **"Free shipping"**, then condition 1 should be `d` (not `d AND f`). This would require re-evaluating the task structure, as it would leave `f` unused.  

---

## **Unresolved Alternatives**  
- **Conflict in Condition 1:**  
  - **Task Structure:** Requires `d AND f` for **"Free shipping"**.  
  - **Sources (H02, H19):** `d` alone triggers **"Free shipping"**.  
- **Ambiguity in Condition 3:**  
  - **H09** implies `e OR f` could trigger **"CNY 20 off"**, but the task structure requires `c AND e` for this promotion.  
- **Unconfirmed Default:**  
  - The default ("No promotion") may not apply if `d` is true (H02, H19), suggesting **"Free shipping"** always overrides the default.  

---

## **Action Plan for Future Cases**  
1. **Check `d` (subtotal ≥200)** first. If true:  
   - Apply **"Free shipping"** (H02, H19).  
   - **Ignore** `f` (order day) unless `d` is false.  
2. **If `d` is false**, check `a AND b` (first order + member). If true:  
   - Apply **"Double points"** (H10, H11).  
3. **If `a AND b` is false**, check `c AND e` (app + store-brand item). If true:  
   - Apply **"CNY 20 off"** (H04).  
4. **If all are false**, apply **"No promotion"** (H07).  

--- 

**Note:** The task structure’s requirement that all six facts are used once in the three conditions is **incompatible** with sources like H02 and H19, which treat `d` alone as a sufficient trigger for **"Free shipping"**. This discrepancy must be resolved to align the decision procedure with the task structure.