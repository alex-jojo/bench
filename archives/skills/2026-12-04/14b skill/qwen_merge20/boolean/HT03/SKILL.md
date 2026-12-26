

# **Decision Procedure for Hotel Selection (Instance-Specific Guidance)**

---

### **Key Conditions & Labels Mapping**  
**Ordered Conditions (Priority):**  
1. **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
2. **Condition b**: Final intercity leg is a train (high-speed or conventional).  
3. **Condition d**: Arrival at or after 22:00 on check-in date.  

**Default**: Qinglan Hotel (unless explicitly ruled out).  

---

### **Condition-Label Mapping**  
1. **If Condition a is true** → **Songting Hotel** (overrides other conditions).  
   - *Evidence*: H07 (Qinglan), H09 (Songting), H16 (Hechuan), H17 (Songting).  
   - *Conflict*: H17 explicitly confirms **a = true → Songting**, overriding earlier mappings (e.g., H07).  

2. **If Condition b is true** → **Yunbo Hotel**.  
   - *Evidence*: H02, H04, H13, H14 (Qinglan excluded), H10 (Songting excluded).  
   - *Conflict*: H08 and H10 suggest **b = true + e = true → Songting**, but this may be an exception.  

3. **If Condition d is true** → **Yunbo Hotel**.  
   - *Evidence*: H02, H11, H20.  
   - *Conflict*: H01 and H08 suggest **d = true + e = true → Songting**, but this may require combining with e.  

4. **Default (all conditions a, b, d false)** → **Qinglan Hotel** (unless ruled out by feedback).  
   - *Evidence*: H18 (Hechuan invalid).  

---

### **Unresolved Conflicts**  
- **a = true** maps to **Songting** (H17), but earlier sources (H07, H16) suggest **Qinglan** or **Hechuan**.  
- **b = true** maps to **Yunbo** (H02, H13), but **b = true + e = true** may map to **Songting** (H08, H10).  
- **d = true** maps to **Yunbo** (H11, H20), but **d = true + e = true** may map to **Songting** (H01, H08).  

---

### **Instance-Specific Guidance**  
1. **Prioritize Condition a** first. If true, select **Songting Hotel**.  
2. If **a = false**, check **Condition b**. If true, select **Yunbo Hotel**.  
3. If **b = false**, check **Condition d**. If true, select **Yunbo Hotel**.  
4. If all conditions fail, use the **default (Qinglan Hotel)**.  

---

### **Exceptions & Overrides**  
- **a = true** overrides **b** or **d**.  
- **b = true + e = true** may map to **Songting Hotel** (H08, H10).  
- **d = true + e = true** may map to **Songting Hotel** (H01, H08).  

---

### **Example Workflow**  
1. **Check Condition a**:  
   - If true → **Songting Hotel**.  
   - If false → Proceed.  

2. **Check Condition b**:  
   - If true → **Yunbo Hotel**.  
   - If false → Proceed.  

3. **Check Condition d**:  
   - If true → **Yunbo Hotel**.  
   - If false → Use **Qinglan Hotel**.  

---

### **Unresolved Alternatives**  
- **b = true + e = true** → Ambiguity between **Yunbo** (H02) and **Songting** (H08).  
- **d = true + e = true** → Ambiguity between **Yunbo** (H11) and **Songting** (H01).  
- **c = true** (3+ nights) or **f = true** (group size) may influence selection but are not explicitly tested.  

---

### **Final Rule**  
> **If Condition a is true, select Songting Hotel. Otherwise, if Condition b or d is true, select Yunbo Hotel. If all are false, default to Qinglan Hotel.**  

**Note:** Conflicts in combinations (e.g., **a + e**, **b + e**) may require further testing.