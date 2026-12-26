

# Skill for Future Cases: Promotion Decision Procedure

## **Conditions and Labels Mapping**
Based on the task definition and historical observations, the three conditions and their associated promotions are structured as follows:

1. **Condition 1**: `a AND d` (First order **and** subtotal ≥ CNY 200) → **"Double points"**  
   - Supported by H01, H10, H15, H17.  
   - Overrides other promotions if true.  

2. **Condition 2**: `b AND c` (Member **and** app order) → **"CNY 20 off"**  
   - Confirmed in H13, H08, H15.  
   - Overrides "Double points" if true (H15).  

3. **Condition 3**: `e OR f` (Store-brand item **or** weekend order) → **"Free shipping"**  
   - Validated in H04, H05, H18, H20.  
   - Overrides earlier conditions if true (H04, H05).  

---

## **Decision Procedure**
Evaluate the conditions in **order** (Condition 1 → 2 → 3). Apply the **first true condition**. If all are false, use the **default**: **"No promotion"**.

### **Step-by-Step Evaluation**
1. **Check Condition 1**:  
   - If `a` (first order) **and** `d` (subtotal ≥ CNY 200) are true → apply **"Double points"**.  
   - **Example**: H10 (a=true, d=true) → "Double points".  

2. **If Condition 1 is false**, check **Condition 2**:  
   - If `b` (member) **and** `c` (app order) are true → apply **"CNY 20 off"**.  
   - **Example**: H13 (b=true, c=true) → "CNY 20 off".  

3. **If Condition 2 is false**, check **Condition 3**:  
   - If `e` (store-brand item) **or** `f` (weekend order) is true → apply **"Free shipping"**.  
   - **Example**: H04 (f=true) → "Free shipping".  

4. **If all conditions are false**, apply **"No promotion"**.  
   - **Example**: H07 (d=true but other facts false) → "No promotion".  

---

## **Key Conflicts and Notes**
- **Conflict**: H02 claims `a` alone triggers "Double points", but Condition 1 requires `a AND d`.  
  - **Resolution**: If `d` is false, Condition 1 is false, and the default applies unless another condition (e.g., `a` alone) is explicitly part of Condition 1. However, the task requires each fact to be used once across conditions. Thus, `a` cannot be used in both Condition 1 (a AND d) and another condition. This discrepancy suggests a possible misalignment in historical data.  
  - **Guidance**: If `a` is true and `d` is false, prioritize checking if `a` alone is part of a different condition (not supported by current evidence).  

- **Conflict**: H08 and H13 both link `b AND c` to "CNY 20 off", but H08 also involves `f` (weekend).  
  - **Resolution**: Condition 2 is explicitly `b AND c`, and `f` is reserved for Condition 3 (`e OR f`).  

- **Unresolved**: Whether `e` (store-brand item) alone or with other facts can trigger "Free shipping" (H01, H19).  
  - **Guidance**: Test `e` in Condition 3 (`e OR f`) even if `f` is false.  

---

## **Instance-Specific Guidance**
- **Prioritize Conditions**:  
  - Always evaluate **Condition 1 (a AND d)** first, as it directly ties to the first order and subtotal.  
  - If `a` is true but `d` is false, proceed to **Condition 2 (b AND c)**.  
  - If `b` or `c` is false, check **Condition 3 (e OR f)**.  

- **Avoid Assumptions**:  
  - Do not assume "Double points" applies if `a` is true but `d` is false (H02).  
  - Do not assume "CNY 20 off" applies unless `b AND c` are explicitly true (H08, H13).  

- **Test Edge Cases**:  
  - If `f` is true (weekend), apply **"Free shipping"** immediately (H04, H05).  
  - If `e` is true (store-brand item), it may override other promotions (H18).  

---

## **Cited Trajectories**
- **H01**: Confirmed `a AND d` → "Double points".  
- **H04**: Confirmed `f` → "Free shipping".  
- **H13**: Confirmed `b AND c` → "CNY 20 off".  
- **H15**: Confirmed `b AND c` overrides `a AND d`.  
- **H07**: Default "No promotion" when all conditions are false.  

--- 

**Unresolved**: Whether `a` alone (without `d`) or `d` alone can trigger promotions (e.g., "Double points" or "Free shipping"). Future data is needed to clarify.