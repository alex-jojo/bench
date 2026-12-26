

```markdown
## Decision Procedure for Hotel Selection

**Priority Order of Evaluation**:  
1. **Condition a** (meeting starts strictly before 09:00 on the day after check-in)  
2. **Condition d** (arrival after 22:00 on the check-in date)  
3. **Condition e** (first visit to the destination city)  
4. **Default** (if all three conditions are false)  

---

### **Condition a (Meeting Before 09:00)**  
- **Mapped to**: **Songting Hotel** (confirmed by H06 and H10, where `a = true` and feedback ruled out Hechuan).  
- **Conflict Note**: H05 and H19 suggest `a → Qinglan`, but these cases may involve other conditions overriding `a`.  

---

### **Condition d (Arrival After 22:00)**  
- **Mapped to**: **Qinglan Hotel** (confirmed by H14, H19, and H18).  
- **Conflict Note**: H12 (f = true → Qinglan) and H14 (e = true → Qinglan) support this mapping.  

---

### **Condition e (First Visit)**  
- **Mapped to**: **Qinglan Hotel** (confirmed by H14).  
- **Conflict Note**: H12 (f = true → Qinglan) and H19 (a = true → Qinglan) may overlap with this mapping.  

---

### **Default (All a, d, e False)**  
- **Mapped to**: **Qinglan Hotel** (default for H02 is not Hechuan; H12 and H14 suggest Qinglan as a fallback).  
- **Unresolved**: No explicit default mapping in sources, but Qinglan is the most consistent fallback.  

---

### **Unresolved Conflicts**  
1. **Condition b (Train Arrival)**:  
   - Sources conflict between **Yunbo** (H03, H11, H16) and **Qinglan** (H09, H13, H18).  
   - **Action**: Prioritize train arrival as a separate condition if it appears in the three ordered conditions.  

2. **Condition c (Three Consecutive Nights)**:  
   - Consistently maps to **Hechuan Hotel** (H15, H20).  

3. **Condition f (Multiple Travelers)**:  
   - Maps to **Qinglan Hotel** (H12), but not part of the three ordered conditions.  

---

### **Instance-Specific Guidance**  
- **Prioritize `a` over `d` and `e`** when evaluating.  
- **Avoid Hechuan Hotel** in cases where `a` is true (H01, H08).  
- **Qinglan Hotel** is the safest default if `a`, `d`, and `e` are false.  
- **Check for condition c (Hechuan)** if the stay spans three nights.  
```