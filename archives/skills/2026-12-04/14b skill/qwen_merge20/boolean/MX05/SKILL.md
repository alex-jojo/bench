

# Merged Priority Decision Procedure for Email Triage

## **Priority Conditions and Order**
Evaluate conditions in the following order. The first true condition determines the priority. If all are false, use **P3** as the default.

### **Condition 1: Critical Service Impact**  
If **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true → **P0**.  
- *Example:* H20 (a, b, c all true → P0).  
- *Conflict:* H12 claims a, b, c all true with workaround (c = false), but feedback invalidates this. Clarify: **c = true** (no workaround) is required for P0.

---

### **Condition 2: Deadline or Workaround Absence**  
If **d (deadline)** is true **OR** **c (no workaround)** is true → **P1**.  
- *Example:* H06 (d and c → P1).  
- *Conflict:* H18 (d = true, a and b = false → P2, but condition 2 would trigger P1). Clarify: **d alone** may map to **P1**, not P2 (see H18 for unresolved conflict).

---

### **Condition 3: Urgency Request or Executive Sender**  
If **e (executive sender)** is true **OR** **f (urgent request)** is true → **P2**.  
- *Example:* H01 (e = true → P2).  
- *Conflict:* H03 (e = true, no urgency factors → P1, contradicting H01’s P2). Clarify: **e alone** may sometimes map to **P1** if no urgency factors (see H03 for unresolved alternative).

---

### **Default (P3)**  
If none of the above conditions apply → **P3**.  
- *Example:* H05 (e and f = true, but no d → P3).  
- *Key Rule:* **d is critical** for higher priority (H05, H11). Without d, even e/f = true → **P3**.

---

## **Unresolved Conflicts and Alternatives**
1. **Condition 1 (a, b, c):**  
   - H12 claims **a, b, c all true** with **workaround** (c = false), but feedback invalidates this. Clarify: **c = true** (no workaround) is required for P0.  
   - *Alternative:* Could **a and b** alone (with or without c) trigger **P0**? Unconfirmed.

2. **Condition 2 (d or c):**  
   - H18 (d = true, a and b = false) → P2, but condition 2 would trigger **P1**. Clarify: **d alone** may map to **P1**, not P2 (H18 is unresolved).  

3. **Condition 3 (e or f):**  
   - H03 (e = true, no urgency factors) → P1, but H01 (e = true) → P2. Clarify: **e alone** may sometimes map to **P1** if no urgency factors (H03).  

4. **Deadline (d) vs. Urgency (f):**  
   - H05 (e and f = true, d = false) → P3.  
   - H11 (a, d = true, no e/f) → P0.  
   - *Conflict:* d can trigger P0 (H11) or P1 (H18), but **f** alone may not (H05).  

---

## **Instance-Specific Guidance**
- **P0** requires **a, b, c** all true.  
- **P1** is triggered by **d or c** (even without a, b).  
- **P2** applies if **e or f** is true **and** higher conditions (P0/P1) are not met.  
- **P3** is the default unless urgency (e/f) or deadline (d) is explicitly stated.  

---

## **Key Takeaways**
- **d (deadline)** is a critical factor for higher priority (P0/P1).  
- **a, b, c** together are the strongest trigger for **P0**.  
- **e or f** may trigger **P2**, but conflicts exist with **P1** (see H03, H18).  
- **Workaround availability (c)** is a double-edged sword: it can block P0 (H20) or trigger P1 (H06).  

**Note:** Conflicts in mapping (e.g., e → P1 vs. P2) require further validation. Prioritize **explicit urgency (f)** over sender role (e) when conditions are ambiguous.