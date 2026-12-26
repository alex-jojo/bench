

# Merged Priority Decision Procedure

**Decision Procedure:**

Evaluate the following conditions **in order**. The **first true condition** determines the priority. If all are false, use the **default (P3)**.

---

### **Condition 1 (P0):**  
**a (service failure) AND b (business affected) AND c (no workaround)**  
- **Priority:** `P0`  
- **Justification:** Critical failure blocking customer operations with no resolution.  
- **Examples:** H02, H06, H14, H18  

---

### **Condition 2 (P1):**  
**d (deadline) OR e (executive sender) OR f (urgent request)**  
- **Priority:** `P1`  
- **Justification:** Deadline, executive involvement, or explicit urgency signals higher priority.  
- **Examples:** H01, H08, H09, H16, H19  

---

### **Condition 3 (P2):**  
**c (no workaround) AND d (deadline) OR e (executive) AND f (urgent request)**  
- **Priority:** `P2`  
- **Justification:** Combines operational urgency (no workaround + deadline) or executive urgency.  
- **Examples:** H11, H13, H12  

---

### **Default (P3):**  
If **none** of the above conditions are true.  
- **Priority:** `P3`  
- **Justification:** No critical failure, deadline, or urgency indicators.  

---

## **Key Conflicts & Unresolved Alternatives**  
1. **H10 Conflict:**  
   - **Observation:** a, b, c are true, but d is false. Feedback labels this as **P1**, contradicting the rule that a, b, c alone → P0.  
   - **Possible Resolution:** Requires clarification—does **d (deadline)** need to be true to trigger P0, or is it optional?  

2. **H15 Conflict:**  
   - **Observation:** a (service failure) and f (urgent request) are true, but b (business impact) is false. Feedback labels this as **P3**, contradicting the rule that f → P1.  
   - **Possible Resolution:** Business impact (b) may be a **prerequisite** for urgency (f) to elevate priority.  

3. **H19 vs. H07 Conflict:**  
   - **Observation:** e (executive) and f (urgent) together → P1 (H19), but f alone → P0 (H07).  
   - **Possible Resolution:** Urgency (f) alone triggers P0 **only if** a, b, c are true. Otherwise, e/f → P1.  

---

## **Instance-Specific Guidance**  
- **P0 is reserved for critical failures (a + b + c)**. Do not rely on deadlines (d) or executive status (e) alone.  
- **P1 is triggered by deadlines (d), executives (e), or urgency (f)**, but **only if a, b, c are not all true**.  
- **P2 applies to combinations like c + d or e + f**, but its role is less defined.  
- **P3 is the fallback** unless higher conditions are met.  

---

## **Final Skill Summary**  
> **If a service failure (a), business impact (b), and no workaround (c) are all true → P0.**  
> **Else if a deadline (d), executive sender (e), or urgent request (f) is true → P1.**  
> **Else if no workaround (c) and deadline (d) are true, or executive (e) and urgent (f) are true → P2.**  
> **Else → P3.**  

**Note:** Conflicts in H10, H15, and H19 suggest policy nuances (e.g., business impact as a prerequisite for urgency). Clarify these exceptions with updated policy documentation.