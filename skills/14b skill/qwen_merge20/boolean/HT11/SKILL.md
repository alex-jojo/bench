

# Decision Procedure for Hotel Selection

## **Ordered Conditions and Default Mapping**
Evaluate the following conditions in order. The first true condition determines the hotel. If all are false, use the default.

---

### **1. Early Meeting (a = true)**  
**Hotel: Hechuan Hotel**  
- **Rule**: If the first meeting starts strictly before 09:00 on the morning after check-in, select **Hechuan Hotel**.  
- **Supporting Sources**: H04, H12, H13, H14, H15, H19 (note: H19 conflicts with this mapping, suggesting Songting Hotel; this discrepancy requires further validation).  
- **Conflict**: H17 and H19 indicate **a** might map to **Songting Hotel**, but most sources align **a** with **Hechuan Hotel**.

---

### **2. Late Arrival (d = true)**  
**Hotel: Yunbo Hotel**  
- **Rule**: If the lead guest arrives at or after 22:00 on the check-in date, select **Yunbo Hotel**.  
- **Supporting Sources**: H02, H07, H11, H16.  
- **Note**: **d** takes precedence over **e** (first visit) in H02 and H07.

---

### **3. First Visit + 3 Nights (e = true AND c = true)**  
**Hotel: Hechuan Hotel**  
- **Rule**: If the lead guest is visiting the city for the first time and the stay includes at least three consecutive nights, select **Hechuan Hotel**.  
- **Supporting Sources**: H01, H10.  
- **Conflict**: H16 (e = true, d = true, b = true) maps to **Yunbo Hotel**, suggesting **d** may override this condition.

---

### **Default (All conditions false)**  
**Hotel: Qinglan Hotel**  
- **Rule**: If none of the above conditions are met, select **Qinglan Hotel**.  
- **Supporting Sources**: H03 (incorrect submission of Qinglan confirmed as default), H18 (default not explicitly tested).

---

## **Unresolved Conflicts**  
1. **Condition a** maps to **Hechuan Hotel** in most sources (H04, H14, H15), but **H17 and H19** suggest **Songting Hotel**. Further data is needed to resolve this.  
2. **Condition d** (arrival after 22:00) may override **e AND c** (H16), but this is untested in other scenarios.  
3. **Condition b AND c** (train + 3 nights) maps to **Hechuan Hotel** (H06, H20) or **Yunbo Hotel** (H18), indicating ambiguity.  

---

## **Instance-Specific Guidance**  
- **Prioritize**:  
  - **a** (early meeting) > **d** (late arrival) > **e AND c** (first visit + 3 nights).  
- **Avoid**:  
  - Assuming **a** maps to **Songting Hotel** without additional validation.  
  - Using **b AND c** unless explicitly tested.  
- **Default**: Use **Qinglan Hotel** only when all conditions fail.  

---

## **Example Trajectory**  
- **Input**:  
  - **a = true** (meeting at 08:30),  
  - **d = false** (arrival at 20:30),  
  - **e = false** (return visit),  
  - **c = false** (2-night stay).  
- **Decision**: **Hechuan Hotel** (condition **a** is true).  

- **Input**:  
  - **d = true** (arrival at 23:10),  
  - **e = true** (first visit),  
  - **b = false** (flight).  
- **Decision**: **Yunbo Hotel** (condition **d** is true).  

- **Input**:  
  - **e = true**, **c = true**, **a = false**, **d = false**.  
- **Decision**: **Hechuan Hotel** (condition **e AND c** is true).  

- **Input**:  
  - All conditions false.  
- **Decision**: **Qinglan Hotel** (default).  

---

## **Next Steps**  
- Validate **a** → **Hechuan Hotel** vs. **Songting Hotel** with additional data.  
- Clarify whether **d** overrides **e AND c** (H16).  
- Confirm **b AND c** mapping (H18 vs. H06/H20).