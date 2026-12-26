

# Email Priority Decision Procedure

## **Ordered Conditions and Default Priority Mapping**

### **Condition 1 (P0):**  
**Service failure (a)** **AND** **customer impact (b)** **AND** **no workaround (c)**  
- If **a**, **b**, and **c** are all **true**, assign **P0**.  
- This represents the highest urgency: critical service failure, business impact, and no solution available.  
- **Examples**: H06, H10, H14 (invalidates P0 when **a** is false).

---

### **Condition 2 (P1):**  
**Deadline (d)** **AND** (**customer impact (b)** **OR** **no workaround (c)**)  
- If **d** is **true** and **b** or **c** is **true**, assign **P1**.  
- This covers deadlines tied to business impact or lack of workaround.  
- **Examples**: H08 (c and d), H17 (d and c), H18 (a and c, but d is false → not P1), H12 (b and c with d → P1).

---

### **Condition 3 (P2):**  
**Urgent request (f)** **AND** **customer impact is not present (¬b)**  
**OR**  
**Executive sender (e)** **AND** **urgent request (f)**  
- If either of these is true, assign **P2**.  
- This prioritizes urgency from explicit requests or executive involvement, **unless** business impact is present.  
- **Examples**: H03 (f and ¬b), H19 (e and f), H16 (e, b, c → P2 due to e and f, not P1).

---

### **Default (P3):**  
If **none of the above conditions** are met, assign **P3**.  
- This includes cases with deadlines (d) but **no business impact or workaround issues**, or urgency requests (f) **without** customer impact.  
- **Examples**: H01, H05, H15 (all conditions false).

---

## **Instance-Specific Guidance**

- **P0 overrides all**: If **a**, **b**, and **c** are true, no other conditions matter.  
- **Deadlines (d)** require **b** or **c** to trigger **P1**. **d alone** (e.g., H04) is **not sufficient** for P1 unless paired with **b** or **c**.  
- **Urgent requests (f)** **without** **b** (customer impact) or **c** (no workaround) **default to P2**, even if **e** (executive) is present.  
- **Executive sender (e)** **alone** does **not** trigger higher priority unless paired with **f** (urgent request) or **b** (customer impact).  
- **Workarounds (¬c)** **mitigate urgency**: If a workaround exists, deadlines or urgency requests may not justify higher priority (e.g., H12: f and b with c → P1, but f and b with ¬c → P0? No, H12 shows f and b with c → P1, but H03 shows f and ¬b → P2).

---

## **Unresolved Alternatives**  
- **Does (f AND d)** alone trigger **P0** (H20)?  
  - Conflicting evidence: H20 claims **f AND d → P0**, but H14 (d and e with b and c) shows **d AND e** does **not** trigger P0.  
  - **Current stance**: **P0** requires **a**, **b**, and **c**. **f AND d** may map to **P1** unless **a** is also true.  
- **Does (e AND b)** without **c** or **d** map to **P1**?**  
  - Unclear. H16 shows **e, b, c → P2**, but **e, b, ¬c** could be **P1** or **P2**.  

---

## **Final Rule Summary**  
1. **P0**: (a AND b AND c)  
2. **P1**: (d AND (b OR c))  
3. **P2**: (f AND ¬b) OR (e AND f)  
4. **Default (P3)**: All conditions false.