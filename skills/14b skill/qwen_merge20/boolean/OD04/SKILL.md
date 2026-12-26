

# Combined Decision Procedure for Promotion Application

## **Structured Conditions and Labels**
The three conditions and their corresponding promotions are defined as follows, using all six facts exactly once across the conditions:

1. **Condition 1**: `a AND b` (First order + Member) → **"Double points"**  
   - Supported by H01, H04, H08, H19.  
   - Overrides other conditions if true.  

2. **Condition 2**: `c AND e` (App order + Store-brand item) → **"CNY 20 off"**  
   - Supported by H07, H14.  
   - Conflicts with H12 (which maps `e AND f` to "Free shipping") but is prioritized here.  

3. **Condition 3**: `d AND f` (Subtotal ≥ CNY200 + Weekend order) → **"Free shipping"**  
   - Supported by H09, H12, H15, H20.  

## **Evaluation Order and Default**
- Evaluate conditions **in sequence**:  
  - If **Condition 1** is true, apply **"Double points"**.  
  - If **Condition 2** is true, apply **"CNY 20 off"**.  
  - If **Condition 3** is true, apply **"Free shipping"**.  
- If **none** of the conditions are met, apply the **default**: **"No promotion"**.

---

## **Instance-Specific Guidance and Conflicts**

### **Key Conflicts and Resolutions**
1. **H02 (a AND d → "CNY 20 off")**  
   - **Conflict**: Does not align with the above structure (Condition 2 requires `c AND e`).  
   - **Resolution**: Assume `c` or `e` is false in H02, making Condition 2 inapplicable. Default applies unless another condition is met.

2. **H07 (d AND e → "CNY 20 off")**  
   - **Conflict**: Condition 2 requires `c` (app order) to be true.  
   - **Resolution**: Assume `c` is false in H07, making Condition 2 false. If `d AND e` is true, it may trigger a different untested condition (e.g., `e` alone), but this is unresolved.

3. **H12 (e AND f → "Free shipping")**  
   - **Conflict**: Condition 3 requires `d` (subtotal ≥ CNY200).  
   - **Resolution**: Assume `d` is false in H12, making Condition 3 false. If `e AND f` is true, it may trigger an untested rule (e.g., `f` alone), but this is unresolved.

4. **H20 (a, c, e → "Free shipping")**  
   - **Conflict**: Condition 2 (`c AND e`) is true, which would trigger "CNY 20 off", not "Free shipping".  
   - **Resolution**: Assume Condition 2 is evaluated **after** Condition 1. If `a AND b` is false, Condition 2 is applied, and `a, c, e` may trigger a different untested rule (e.g., `a AND c`), but this is unresolved.

---

## **Unresolved Alternatives**
- **Priority of Conditions**: The exact evaluation order (e.g., `a AND b` vs. `c AND e`) may vary, but the above order is supported by H01, H07, H12, and H17.  
- **Ambiguous Mappings**:  
  - `e` alone (store-brand item) may trigger "CNY 20 off" or "Double points" in some cases (H07, H14).  
  - `f` (weekend) may trigger "Free shipping" independently of `d` (H12, H15).  
- **Missing Rules**: No evidence confirms promotions for conditions like `a AND c` (H20) or `b AND f` (H09, H12).

---

## **Final Skill Summary**
> **If** the customer is a first-time order (`a`) **and** a Member (`b`), apply **"Double points"**.  
> **Else if** the order is via the app (`c`) **and** includes a store-brand item (`e`), apply **"CNY 20 off"**.  
> **Else if** the subtotal is ≥ CNY200 (`d`) **and** the order was placed on a weekend (`f`), apply **"Free shipping"**.  
> **Else**, apply **"No promotion"**.  

**Note**: Conflicts in H02, H07, H12, and H20 suggest that some conditions may be untested or misaligned. Future cases should prioritize checking the above conditions in order and validate unresolved mappings (e.g., `e` alone, `f` alone).