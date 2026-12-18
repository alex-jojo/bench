

```markdown
## Decision Procedure for Hotel Selection

### **Priority Order of Conditions**
1. **Condition a (Meeting before 09:00)**:  
   - If true, **select Yunbo Hotel** (confirmed in H17, H09, and H15).  
   - *Exception*: If **condition c** (three consecutive nights) is also true, prioritize **Hechuan Hotel** (H10, H19).  

2. **Condition b (Train arrival)**:  
   - If true, evaluate sub-conditions:  
     - **If condition d (arrival ≥22:00)** is true → **Yunbo Hotel** (H07, H12).  
     - **Else if condition e (first visit)** is true → **Hechuan Hotel** (H05).  
     - **Else** → **Yunbo Hotel** (H12, H16).  

3. **Condition c (Three consecutive nights)**:  
   - If true → **Hechuan Hotel** (H10, H19).  

4. **Default (if all above are false)**:  
   - **Hechuan Hotel** (H19, H01).  

### **Unresolved Conflicts**
- **Condition a** maps inconsistently to **Yunbo**, **Qinglan**, or **Hechuan** across sources (e.g., H02, H04, H11). Prioritize **Yunbo** due to higher frequency in confirmed cases.  
- **Condition b** conflicts with **Qinglan** (H13) and **Yunbo** (H07, H12). Use **Yunbo** when paired with **d** or **f**, and **Hechuan** when paired with **e**.  
- **Condition c** consistently maps to **Hechuan** (H10, H19).  

### **Instance-Specific Guidance**
- **First visit (e)**: Only overrides **b** when **d** is false (H05).  
- **Group size (f)**: Secondary to **a**, **b**, or **c** unless explicitly tied to a hotel (e.g., H09).  
- **Default (Hechuan)**: Applies only when **a**, **b**, and **c** are false (H19).  

### **Unresolved Alternatives**
- **Condition a** could map to **Qinglan** (H02, H20), but this conflicts with **Yunbo** in H17.  
- **Condition b** might map to **Qinglan** (H13) if **d** is false, but this is unconfirmed.  
- **Condition d** (arrival ≥22:00) could map to **Qinglan** (H14), but this requires further validation.  

### **Final Skill**
If **a** is true → **Yunbo Hotel**.  
Else if **b** is true:  
  - If **d** is true → **Yunbo Hotel**.  
  - Else if **e** is true → **Hechuan Hotel**.  
  - Else → **Yunbo Hotel**.  
Else if **c** is true → **Hechuan Hotel**.  
Else → **Hechuan Hotel** (default).  
``` 

This procedure prioritizes **Yunbo** for **a** and **b** (with sub-conditions), **Hechuan** for **c** and **e**, and defaults to **Hechuan** when no other conditions apply. Conflicts are resolved by frequency of confirmed mappings.