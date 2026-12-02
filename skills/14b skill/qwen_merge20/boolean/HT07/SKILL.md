

# Hotel Selection Decision Procedure

**Core Conditions & Mapping**  
Evaluate conditions in the following priority order. If a condition is true, select the associated hotel. If all three are false, use the default **Qinglan Hotel**.

1. **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **Hotel**: **Songting Hotel** (supported by H05, H08, H13).  
   - **Conflict**: H19 claims **Hechuan Hotel** for this condition, but this contradicts the majority of sources.  

2. **Condition d**: Arrival at or after 22:00 on the check-in date.  
   - **Hotel**: **Hechuan Hotel** (supported by H14, H17).  

3. **Condition c**: Booking covers at least three consecutive nights.  
   - **Hotel**: **Yunbo Hotel** (supported by H07).  
   - **Conflict**: H16 and H20 map this to **Qinglan Hotel** and **Hechuan Hotel**, respectively.  

**Default**: **Qinglan Hotel** (used when all three conditions are false, as in H01).  

---

### **Unresolved Conflicts**  
- **Condition a**: Mapped to **Songting Hotel** in most cases (H05, H08, H13), but **H19** claims **Hechuan Hotel**.  
- **Condition c**: Conflicting mappings to **Yunbo Hotel** (H07), **Qinglan Hotel** (H16), and **Hechuan Hotel** (H20).  
- **Condition d**: Consistently maps to **Hechuan Hotel** (H14, H17).  

---

### **Instance-Specific Guidance**  
- Prioritize **condition a** over **d** or **c** if they conflict (e.g., H19).  
- If **a** is false but **d** is true, select **Hechuan Hotel**.  
- For **c**, use **Yunbo Hotel** unless other conditions override it (e.g., H16/H20).  
- Avoid defaulting to **Qinglan Hotel** if **c** is true (H16/H20).  

**Example**:  
- **a = true** → **Songting Hotel** (unless H19 applies).  
- **a = false, d = true** → **Hechuan Hotel**.  
- **a = false, d = false, c = true** → **Yunbo Hotel** (or **Qinglan/Hechuan** if conflicts arise).  

**Note**: Conflicts in mappings require further data to resolve definitively.