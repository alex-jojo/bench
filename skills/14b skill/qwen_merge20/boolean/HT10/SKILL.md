

# Decision Procedure for Hotel Selection

## **Ordered Conditions and Hotel Mappings**
Evaluate the following conditions **in this order**. The first true condition determines the hotel. If all are false, use the default.

---

### **1. Condition a: Early Morning Meeting**
- **If true**: Select **Yunbo Hotel**.  
  - **Evidence**: Confirmed in **H18** (meeting at 08:30 → Yunbo).  
  - **Exceptions**:  
    - **H01** (Hechuan) and **H04/H08** (Qinglan) are **incorrect** when **a** is true (per **H05**, **H16**, and **H19**).  
    - **Hechuan Hotel** is **excluded** when **a** is true (per **H05**, **H16**).

---

### **2. Condition d: Late Arrival (≥ 22:00 on Check-in Date)**
- **If true**: Select **Yunbo Hotel**.  
  - **Evidence**: Confirmed in **H09**, **H12**, and **H13** (arrival at 22:30–23:10 → Yunbo).  
  - **Exceptions**:  
    - **Hechuan Hotel** is **excluded** when **d** is true (per **H13**).  
    - **Qinglan Hotel** is **excluded** when **d** is true (per **H19**).

---

### **3. Condition c: 3+ Consecutive Nights**
- **If true**: Select **Qinglan Hotel**.  
  - **Evidence**: Confirmed in **H07**, **H11**, and **H14** (3+ nights → Qinglan).  
  - **Exceptions**:  
    - **Songting Hotel** is **excluded** when **c** is true (per **H20**).  

---

### **Default Option**
- **If all conditions a, d, c are false**: Select **Songting Hotel**.  
  - **Evidence**: Confirmed in **H15** (no matching conditions → default to Songting).

---

## **Unresolved Conflicts**
- **Condition a** maps to **Yunbo Hotel**, but earlier sources (H01, H04) suggest **Hechuan/Qinglan**. These are **overridden** by **H05**, **H16**, and **H18**.  
- **Condition d** maps to **Yunbo Hotel**, but **H03** (Hechuan) is **excluded** (per **H13**).  
- **Condition c** maps to **Qinglan Hotel**, but **H20** (b AND c → Songting) introduces ambiguity.  

---

## **Instance-Specific Guidance**
- **Prioritize a > d > c** in order.  
- **Avoid Hechuan Hotel** when **a** or **d** is true.  
- **Avoid Qinglan Hotel** when **d** is true (per **H19**).  
- **Verify defaults** only when all three conditions are false.  

--- 

**Final Mapping Summary**  
| Condition | Hotel        |  
|----------|--------------|  
| a (true) | Yunbo Hotel  |  
| d (true) | Yunbo Hotel  |  
| c (true) | Qinglan Hotel|  
| Default  | Songting Hotel|