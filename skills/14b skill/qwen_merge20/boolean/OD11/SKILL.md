

### **Skill for Future Cases**  
**Decision Procedure**  
Evaluate the three conditions in order, using the first true condition to determine the promotion. If all three are false, apply the default **"No promotion"**.  

---

#### **Condition 1: First Order + App + Membership**  
- **Facts**: `a (first order) AND b (member) AND c (app)`  
- **Promotion**: **"Double points"**  
- **Support**:  
  - H09, H11, H19 confirm that this combination triggers **"Double points"**.  
  - Example: If `a`, `b`, and `c` are true (even if `d`, `e`, or `f` are false), **"Double points"** applies.  
- **Conflict**: H13 contradicts this by suggesting `d` (subtotal) is critical, but this likely stems from an incorrect submission in that case.  

---

#### **Condition 2: Subtotal ≥ CNY 200 + Store-Brand Item**  
- **Facts**: `d (subtotal ≥200) AND e (store-brand item)`  
- **Promotion**: **"CNY 20 off"**  
- **Support**:  
  - H05, H08, H17 confirm this combination triggers **"CNY 20 off"**.  
  - Example: If `d` and `e` are true (even if `a`, `b`, `c`, or `f` are false), **"CNY 20 off"** applies.  
- **Conflict**: H13 implies `d` alone may not suffice, but this is not confirmed by other sources.  

---

#### **Condition 3: Weekend Order + Store-Brand Item**  
- **Facts**: `f (weekend) AND e (store-brand item)`  
- **Promotion**: **"Free shipping"**  
- **Support**:  
  - H07, H14, H16 suggest this combination triggers **"Free shipping"**.  
  - Example: If `f` and `e` are true (even if other facts are false), **"Free shipping"** applies.  

---

### **Default: "No promotion"**  
- **Applies when**:  
  - All three conditions fail (e.g., `a`, `b`, `c`, `d`, `e`, or `f` are false in critical combinations).  
  - Example: H13 (e is false) or H12 (all three conditions fail).  

---

### **Instance-Specific Guidance**  
1. **Prioritize Condition 1** (`a AND b AND c`) first. If true, apply **"Double points"**.  
2. If Condition 1 fails, check **Condition 2** (`d AND e`). If true, apply **"CNY 20 off"**.  
3. If Condition 2 fails, check **Condition 3** (`f AND e`). If true, apply **"Free shipping"**.  
4. If all fail, default to **"No promotion"**.  

---

### **Unresolved Alternatives**  
- **Condition 1** may not require all three facts (`a`, `b`, `c`). Some sources (e.g., H11) suggest `a AND c` alone could trigger **"Double points"**.  
- **Condition 2** might not require `e` (e.g., H17 used `d` alone).  
- **Condition 3** may not require `e` (e.g., H14 used `f` alone).  

**Action**: Verify if the conditions strictly require the listed facts or if subsets (e.g., `a AND c` for Condition 1) are sufficient. Use the default if conflicts persist.  

**Trajectory IDs**: H01–H20 (contextualized).