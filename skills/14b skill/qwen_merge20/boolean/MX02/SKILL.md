

# **Email Priority Decision Procedure**  
**Based on Synthesized Rules from Historical Data**  

---

## **Priority Conditions (Ordered by Urgency)**  

### **Condition 1 (P0 - Most Urgent)**  
**Trigger:**  
- **(a ∧ b ∧ c)**: Service failure, business impact, and no workaround.  
- **(a ∧ d)**: Service failure with a stated deadline.  
- **(c ∧ d)**: No workaround and a stated deadline.  
- **(d ∧ f)**: Stated deadline **and** explicit urgent request.  

**Rationale:**  
- Confirmed by **H11** (a ∧ b ∧ c → P0), **H15** (a ∧ d → P0), **H07** (c ∧ d → P0), **H06/H10** (d ∧ f → P0).  
- **H12/H18** suggest (d ∧ e) might also trigger P0, but this is **unconfirmed** due to conflicting feedback (e.g., H19).  

---

### **Condition 2 (P1 - High Urgency)**  
**Trigger:**  
- **(a ∧ b)**: Service failure **and** business impact (even with workaround).  
- **(e ∧ a)**: Executive sender **and** service failure (if b is false).  
- **(d ∧ e)**: Deadline **and** executive sender.  
- **(a ∧ f)**: Service failure **and** urgent request.  
- **(b ∧ c)**: Business impact **and** no workaround.  

**Rationale:**  
- **H03** (e ∧ a → P1 when b = false), **H11/H15** (a ∧ b → P0 if c is true, but P1 otherwise).  
- **H12** (d ∧ e → P0) conflicts with **H19** (e ∧ f → P2), but **H18** (e ∧ f → P0) remains untested.  

---

### **Condition 3 (P2 - Moderate Urgency)**  
**Trigger:**  
- **(d)**: Stated deadline (without a, b, or f).  
- **(f)**: Urgent request (without a, b, or d).  
- **(e ∧ f)**: Executive sender **and** urgent request (if no other conditions apply).  

**Rationale:**  
- **H04** (d → P2), **H20** (f → P2), **H19** (e ∧ f → P2 when a, b, c, d = false).  
- **H17** clarifies that d ∧ f **alone** does not trigger P1 unless b ∧ ¬c is true.  

---

### **Default (P3 - Least Urgent)**  
If **none** of the above conditions are met.  

**Rationale:**  
- **H04/H17** confirm that deadlines or urgency alone (without business impact) map to P2 or P3, depending on context.  

---

## **Unresolved Alternatives**  
1. **(e ∧ f)** may trigger **P0** or **P2** depending on context (e.g., H12 vs. H19).  
2. **(d ∧ e)** could override **P1** conditions (H12) but lacks explicit confirmation.  
3. **(a ∧ b)** without c may trigger **P1** (H03) or **P0** (H11) based on c’s status.  

---

## **Instance-Specific Guidance**  
- **Prioritize P0** for combinations of service failure, business impact, deadlines, or no workaround.  
- **Avoid P0** if **b = false** (no business impact) unless **a ∧ d** or **c ∧ d** are explicitly true.  
- **Treat e ∧ f** as **P2** unless paired with **d** or **a ∧ b** for P0/P1.  
- **Default to P3** if **d** or **f** are present but **b = false** and **a = false**.  

--- 

**Note:** Conflicts in H12/H18 vs. H19 suggest further testing is needed to resolve the exact mapping of **e ∧ f** to P0/P2.