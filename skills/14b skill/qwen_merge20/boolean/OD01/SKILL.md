

### Consolidated Decision Procedure for Promotion Application

#### **Ordered Conditions and Promotions**
Evaluate the following conditions **in sequence** (first to last). The **first true condition** determines the promotion. If all conditions are false, apply the **default**.

1. **Condition 1**: `a (first order) AND b (Member)` → **"Double points"**  
   - *Priority*: Highest. Applies to first-time members regardless of other facts.  
   - *Examples*: H07, H10, H14, H20.  

2. **Condition 2**: `d (subtotal ≥ CNY 200) AND e (store-brand item)` → **"Free shipping"**  
   - *Priority*: Second. Overrides "CNY 20 off" if both `d` and `e` are true.  
   - *Examples*: H01, H18.  

3. **Condition 3**: `c (app order) AND d (subtotal ≥ CNY 200)` → **"CNY 20 off"**  
   - *Priority*: Third. Applies to app users with sufficient subtotal.  
   - *Examples*: H12, H13.  

#### **Default**  
If all three conditions are false → **"No promotion"**.  
- *Example*: H06 (all facts false).  

---

### **Key Guidance**
- **Precedence**: Always evaluate `a AND b` (first condition) first. If true, apply "Double points" immediately.  
- **Conflict Resolution**:  
  - `d AND e` (Free shipping) > `d AND b` (CNY 20 off).  
  - `c AND d` (CNY 20 off) > `e AND f` (Free shipping, if not covered by Condition 2).  
- **Exceptions**:  
  - If `d` is true but `e` is false, do **not** apply "Free shipping" (Condition 2).  
  - If `d` is true but `c` is false, "CNY 20 off" (Condition 3) is not triggered.  

---

### **Unresolved Ambiguities**
- **Condition 3**: The exact pairing of facts for "CNY 20 off" (e.g., `c AND d` vs. `b AND d`) remains ambiguous in some cases (e.g., H05, H17).  
- **Condition 2**: Whether `d AND e` is strictly required for "Free shipping" (H01) or if `e AND f` (H18) is an alternative.  
- **Condition 1**: Whether `a` alone (without `b`) could trigger "Double points" (H16).  

---

### **Future Case Evaluation**
1. **Check `a AND b`** → Apply "Double points" if true.  
2. **Check `d AND e`** → Apply "Free shipping" if true.  
3. **Check `c AND d`** → Apply "CNY 20 off" if true.  
4. **Default to "No promotion"** if none apply.  

**Avoid**: Assuming `d` alone triggers "CNY 20 off" (H05) or `e AND f` triggers "Free shipping" (H18) without verifying higher-priority conditions.