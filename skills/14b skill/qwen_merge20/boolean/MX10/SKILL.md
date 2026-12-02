

# Merged Priority Assignment Skill for Email Urgency

## **Ordered Conditions and Default**
Evaluate the following conditions **in order**. The **first true condition** determines the priority. If **none** are true, use the **default (P3)**.

---

### **1. Service Failure (a)**  
**Condition:** `a` is **true**  
**Priority:** `P0`  
**Rationale:**  
- A service failure (a) **alone** triggers **P0** (H19).  
- If a is true, **no further checks** are needed (H19, H06, H07, H10, H12, H18).  

---

### **2. Deadline + Urgent Request (d AND f)**  
**Condition:** `d` (deadline) **and** `f` (urgent request) are both **true**  
**Priority:** `P0`  
**Rationale:**  
- A **deadline and explicit urgency** (d AND f) override other factors (H02, H10).  

---

### **3. Executive + Urgent Request (e AND f)**  
**Condition:** `e` (executive sender) **and** `f` (urgent request) are both **true**  
**Priority:** `P2`  
**Rationale:**  
- Executive + urgency (e AND f) triggers **P2** unless **a** or **d** is also true (H03, H10, H17).  

---

### **4. Executive + Deadline (e AND d)**  
**Condition:** `e` (executive) **and** `d` (deadline) are both **true**  
**Priority:** `P1`  
**Rationale:**  
- Executive + deadline (e AND d) is a **strong P1** trigger (H08).  

---

### **5. Customer Impact + Deadline (b AND d)**  
**Condition:** `b` (customer affected) **and** `d` (deadline) are both **true**  
**Priority:** `P2`  
**Rationale:**  
- Customer impact + deadline (b AND d) triggers **P2** unless **a** or **f** is also true (H15).  

---

### **6. No Workaround (c)**  
**Condition:** `c` (no workaround) is **true**  
**Priority:** `P0`  
**Rationale:**  
- A **critical issue with no workaround** (c) warrants **P0** even if a is false (H12).  

---

### **7. Service Failure + Customer Impact (a AND b)**  
**Condition:** `a` (service failure) **and** `b` (customer impact) are both **true**  
**Priority:** `P0`  
**Rationale:**  
- A service failure **and** business impact (a AND b) is a **P0** trigger (H06, H18).  

---

### **8. Service Failure + Deadline (a AND d)**  
**Condition:** `a` (service failure) **and** `d` (deadline) are both **true**  
**Priority:** `P0`  
**Rationale:**  
- A service failure **and** deadline (a AND d) is a **P0** trigger (H07, H10).  

---

### **9. Executive Alone (e)**  
**Condition:** `e` (executive) is **true**, and **none** of the above conditions are true  
**Priority:** `P2`  
**Rationale:**  
- An executive sender (e) alone triggers **P2** unless **a**, **d**, or **f** is also true (H16).  

---

### **Default (P3)**  
**Condition:** **None** of the above conditions are true  
**Priority:** `P3`  
**Rationale:**  
- If **a, b, c, d, e, f** are all false, or only **f** is true (without d or a), assign **P3** (H09).  

---

## **Key Exceptions and Notes**
- **a (service failure)** **always overrides** all other conditions (H19).  
- **c (no workaround)** **triggers P0** even if **a** is false (H12).  
- **e (executive)** **alone triggers P2**, but **e + f** or **e + d** may escalate to **P2** or **P1** (H03, H08).  
- **f (urgent request)** **alone does not trigger P0 or P1** unless paired with **d** or **a** (H05, H20).  

---

## **Unresolved Ambiguities**
- **a + d** vs. **a + b**: Both are **P0**, but **a + b + c** is **P1** (H13).  
- **e + f** vs. **d + f**: Both are **P0** (H02) or **P2** (H03), depending on **a**.  
- **c** alone may be **P0**, but **c + b + d** is **P2** (H15).  

Use this structure to evaluate emails systematically.