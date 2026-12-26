

# Consolidated Priority Labeling Skill for Future Cases

## **Decision Procedure**  
Evaluate the following conditions in order. The **first true condition** determines the priority. If all are false, use the **default (P3)**.

---

### **Condition 1: Service Failure (a)**  
- **If** `a` is **true** → **P0**  
  - *Rationale:* Service failure is the highest priority regardless of other factors (H11, H20, H17, H12).  
  - *Unresolved:* Does the presence of a workaround (`¬c`) or deadline (`d`) ever reduce priority? Not confirmed here.

---

### **Condition 2: Urgent Request (f)**  
- **If** `f` is **true** and **a** is **false** → **P0**  
  - *Rationale:* Explicit urgency overrides lower-priority conditions (H02).  
  - *Unresolved:* Conflicts exist (e.g., H19 shows `f` with `b` and `d` may not trigger P0). Further data needed.

---

### **Condition 3: Deadline + Business Impact or No Workaround (d ∧ (b ∨ c))**  
- **If** `d` is **true** and **(b ∨ c)** is **true** → **P1**  
  - *Rationale:* Deadline with business impact or no workaround justifies P1 (H06, H04, H17).  
  - *Unresolved:* Does `d` alone (with `b` and `c` false) ever trigger P1? Not confirmed.

---

### **Condition 4: Executive Sender (e)**  
- **If** `e` is **true** and **none of Conditions 1–3** are true → **P1**  
  - *Rationale:* Executive involvement elevates priority in the absence of higher conditions (H01, H14).  
  - *Unresolved:* Could `e` + `f` trigger P0? Not confirmed.

---

### **Default (if all conditions false):**  
- **P3**  
  - *Rationale:* No urgent, critical, or executive-driven factors present.

---

## **Unresolved Alternatives**  
1. **Service Failure (a) vs. Urgent Request (f):**  
   - H02 confirms `f` → P0 even without `a`, but H19 shows `f` + `b` + `d` → P3.  
   - *Need more data to resolve whether `f` alone is sufficient for P0.*

2. **Deadline (d) Alone:**  
   - H15 shows `d` + `b` + `¬f` → P3, but H06 shows `d` + `c` → P1.  
   - *Unclear if `d` alone (with `b` and `c` false) maps to P1 or P2.*

3. **Executive (e) + Urgent Request (f):**  
   - H13 suggests `f` alone → P2, but H02 shows `f` → P0.  
   - *Need to clarify if `e` + `f` overrides other conditions.*

---

## **Instance-Specific Guidance**  
- **Prioritize P0 immediately** if `a` (service failure) is true.  
- **Use P1** for deadlines (`d`) with business impact (`b`) or no workaround (`c`), or executive involvement (`e`) when no higher conditions are met.  
- **Default to P3** unless urgency (`f`) or critical failure (`a`) is explicitly stated.  
- **Test edge cases** involving `f` with `b`/`d` and `e` to refine rules.