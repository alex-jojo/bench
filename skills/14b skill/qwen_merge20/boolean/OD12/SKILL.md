

# Consolidated Decision Procedure for Promotion Selection

## **Ordered Conditions and Labels**  
The three conditions are evaluated in sequence, with the first true condition determining the promotion. If none apply, the default is **"No promotion"**.  

### **Condition 1: Member + App (b AND c)**  
- **Label**: **"Double points"** (H03, H19)  
- **Conflict Note**: Some sources (H02, H05) incorrectly associate this with **"CNY 20 off"**. Trajectory H03 confirms **"Double points"** as the correct label for this combination.  

### **Condition 2: First Order + Subtotal ≥ CNY 200 (a AND d)**  
- **Label**: **"Double points"** (H10, H17)  
- **Conflict Note**: Sources H01 and H18 incorrectly map this to **"CNY 20 off"**. Trajectory H10 explicitly rules out **"CNY 20 off"** for this condition.  

### **Condition 3: Store-brand Item + Weekend Order (e AND f)**  
- **Label**: **"Free shipping"** (H08, H14)  
- **Conflict Note**: No conflicting sources exist for this condition.  

## **Default (No Condition Met)**  
- **Label**: **"No promotion"** (H12)  

---

## **Key Conflicts and Guidance**  
1. **Condition 1 (b AND c)**:  
   - **Supported**: **"Double points"** (H03, H19).  
   - **Contradicted**: **"CNY 20 off"** (H02, H05).  
   - **Action**: Prioritize **"Double points"** unless higher-priority conditions override.  

2. **Condition 2 (a AND d)**:  
   - **Supported**: **"Double points"** (H10, H17).  
   - **Contradicted**: **"CNY 20 off"** (H01, H18).  
   - **Action**: Use **"Double points"** for first-time orders with subtotal ≥ CNY 200.  

3. **Condition 3 (e AND f)**:  
   - **Consistent**: **"Free shipping"** (H08, H14).  
   - **Action**: Apply **"Free shipping"** if both facts are true.  

4. **Other Combinations (e.g., b AND d, c AND d)**:  
   - **Unresolved**: Trajectory H16 (b AND d → **"CNY 20 off"**) and H15 (c AND d → **"Free shipping"**) suggest conditional mappings, but these are not confirmed as primary conditions.  

---

## **Instance-Specific Guidance**  
- **Check Order of Conditions**:  
  1. **b AND c** → **"Double points"**.  
  2. **a AND d** → **"Double points"**.  
  3. **e AND f** → **"Free shipping"**.  
- **Avoid Assumptions**:  
  - Do not assume **"CNY 20 off"** for **b AND c** (H02, H05).  
  - Do not assume **"CNY 20 off"** for **a AND d** (H01, H18).  
- **Default Behavior**:  
  - If none of the three conditions are met, apply **"No promotion"** (H12).  

---

## **Unresolved Alternatives**  
- **b AND d** (Member + subtotal ≥ CNY 200): Trajectory H16 suggests **"CNY 20 off"**, but this is not tested against higher-priority conditions.  
- **c AND d** (App + subtotal ≥ CNY 200): Trajectory H15 maps to **"Free shipping"**, but this is unconfirmed as a primary condition.  
- **a AND b** (First order + Member): Trajectory H17 links to **"Double points"**, but this is not explicitly tested against other conditions.  

---

**Final Note**: Prioritize the **first three conditions** as defined, and resolve conflicts by favoring sources that explicitly validate the label (e.g., H03, H10, H14). Unconfirmed combinations should be treated as unresolved unless further data is available.