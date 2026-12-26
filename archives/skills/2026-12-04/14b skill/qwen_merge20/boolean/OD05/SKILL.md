

# Consolidated Decision Procedure for Promotion Application

## **Ordered Conditions & Default**
1. **Condition 1**:  
   - **If** `a` (first order) **AND** `d` (subtotal ≥ CNY 200) → **"CNY 20 off"**  
   - *Supported by H01, H13, H18*  

2. **Condition 2**:  
   - **If** `a` (first order) **AND** `b` (member) **AND** `c` (app) → **"Double points"**  
   - *Supported by H06, H12, H15*  

3. **Condition 3**:  
   - **If** `f` (weekend order) → **"Free shipping"**  
   - *Supported by H04, H05, H08, H11*  

4. **Default**:  
   - **"No promotion"** if none of the above conditions apply.  

---

## **Key Conflicts & Ambiguities**
- **Conflict over `d` (subtotal ≥ CNY 200)**:  
  - Some sources (H13, H18) map `d` to **"CNY 20 off"**, while others (H17, H20) map `d` to **"Free shipping"**.  
  - **Resolution**: Prioritize `d` in **Condition 1** (with `a`) for **"CNY 20 off"** unless overridden by earlier conditions (e.g., `f` in Condition 3).  

- **Order of Evaluation**:  
  - **Condition 1** (`a AND d`) takes precedence over **Condition 3** (`f`) in some cases (H13), but **Condition 3** (`f`) overrides other conditions in others (H04, H08).  
  - **Resolution**: Evaluate **Condition 1** first, then **Condition 2**, then **Condition 3**.  

- **Unresolved Mapping**:  
  - `d AND e` (subtotal ≥ 200 + store-brand item) may trigger **"Free shipping"** (H14), but this is unconfirmed.  

---

## **Instance-Specific Guidance**
- **Prioritize** `a AND d` for **"CNY 20 off"** unless `f` (weekend) or `a AND b AND c` (first-time member using app) applies earlier.  
- **Avoid** assuming `d` alone triggers **"CNY 20 off"** or **"Free shipping"** without verifying earlier conditions.  
- **If** `f` (weekend) is true, apply **"Free shipping"** immediately, even if `d` or `a` are also true.  

---

## **Unresolved Alternatives**
- The exact order of conditions (e.g., whether `d` or `f` is evaluated first) is unclear.  
- The role of `e` (store-brand item) in promotions (e.g., `d AND e` for **"Free shipping"**) remains untested.  
- **"Double points"** may also require `b` (member) or `c` (app) in addition to `a` (H06, H12).  

---

## **Example Workflow**
1. Check if `a` (first order) and `d` (subtotal ≥ 200) are true → apply **"CNY 20 off"**.  
2. Else, check if `a`, `b`, and `c` are true → apply **"Double points"**.  
3. Else, check if `f` (weekend) is true → apply **"Free shipping"**.  
4. Else, apply **"No promotion"**.  

**Conflict Note**: If `d` is true but `f` is also true, **"Free shipping"** (Condition 3) overrides **"CNY 20 off"** (Condition 1).