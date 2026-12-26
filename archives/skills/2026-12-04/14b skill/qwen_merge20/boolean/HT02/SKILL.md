

# **Decision Procedure for Hotel Selection**

**Conditions and Hotel Mappings**  
The three ordered conditions and their priority are inferred from the sources, with unresolved conflicts noted. The default is **Qinglan Hotel** unless explicitly ruled out.

---

### **1. Condition (b AND e): Train Arrival + First Visit**  
- **Hotel:** *Hechuan Hotel*  
- **Priority:** Highest  
- **Support:** H07 (train + first visit → Hechuan), H10 (train → Hechuan), H15 (first visit → Hechuan).  
- **Conflict Note:** If (b AND e) is true, it overrides all other conditions.

---

### **2. Condition (c AND d): 3+ Nights + Arrival ≥22:00**  
- **Hotel:** *Qinglan Hotel*  
- **Support:** H16 (3 nights + arrival after 22:00 → Qinglan).  
- **Conflict Note:** H18 rules out Qinglan when (c AND e) are true, but this is an exception requiring further testing.

---

### **3. Condition (a): Meeting Before 09:00**  
- **Hotel:** *Qinglan Hotel* (H01, H05, H19) or *Songting Hotel* (H13, H20).  
- **Conflict Note:** Sources disagree. Prioritize **Qinglan Hotel** unless (a AND e) is true (H09 → Hechuan).  

---

### **Default (All Conditions False):**  
- **Hotel:** *Songting Hotel* (H08) **or** *Qinglan Hotel* (H19).  
- **Conflict Note:** Default is ambiguous. Avoid *Songting Hotel* if (d AND e) are true (H06).

---

### **Instance-Specific Guidance**  
1. **Prioritize (b AND e)** first. If true, select **Hechuan Hotel**.  
2. If false, check **(c AND d)**. If true, select **Qinglan Hotel**.  
3. If false, check **a**. If true, select **Qinglan Hotel** (unless (a AND e) is true → **Hechuan Hotel**).  
4. If all conditions fail, default to **Qinglan Hotel** (unless (d AND e) are true → avoid Songting).  

---

### **Unresolved Conflicts**  
- **a → Qinglan vs. Songting:** Requires further data to resolve.  
- **(c AND e) → Hotel:** H18 rules out Qinglan, but the correct hotel is unknown.  
- **Default Hotel:** Ambiguity between Songting and Qinglan.  

**Final Rule:**  
If **(b AND e)** is true → **Hechuan Hotel**.  
Else if **(c AND d)** is true → **Qinglan Hotel**.  
Else if **a** is true → **Qinglan Hotel** (unless (a AND e) → **Hechuan Hotel**).  
Else → **Default: Qinglan Hotel** (avoid Songting if (d AND e) are true).