

# Priority Decision Procedure for Email Classification

**Key Conditions and Priority Mapping**  
Evaluate conditions in the following order. The first true condition determines the priority. If none apply, default to **P3**.

---

### **Condition 1: Executive Sender (e)**  
- **If e is true** → **P0**  
  - An email from an executive (e.g., COO, manager) is immediately prioritized as **P0**, overriding all other conditions.  
  - *Example:* H01, H19 confirm that executive sender alone justifies **P0**.  

---

### **Condition 2: Service Failure + Business Impact + No Workaround (a AND b AND c)**  
- **If a, b, and c are all true** → **P0**  
  - Critical failure with no resolution and business impact triggers **P0**.  
  - *Example:* H05, H20 confirm this combination as **P0**.  

---

### **Condition 3: Deadline or Urgent Request (d OR f)**  
- **If d (deadline) is true OR f (urgent request) is true** → **P1**  
  - A stated deadline or explicit urgency request triggers **P1**, even if business is unaffected.  
  - *Example:* H02 (d + ¬f → P1), H10 (d AND f → P1).  

---

### **Condition 4: Business Impact + Deadline (b AND d)**  
- **If b (business impact) is true AND d (deadline) is true** → **P1**  
  - This combination overrides lower-priority conditions (e.g., no urgency request).  
  - *Example:* H07, H18 confirm **P1** for this scenario.  

---

### **Condition 5: Urgent Request (f) Without Business Impact**  
- **If f is true AND b is false** → **P2**  
  - Urgency alone justifies **P2** when business is unaffected.  
  - *Example:* H13 (f + d + ¬b → P2).  

---

### **Condition 6: Deadline + No Workaround (d AND c)**  
- **If d is true AND c is true** → **P2**  
  - A deadline with no workaround (even if business is unaffected) triggers **P2**.  
  - *Example:* H06 (d + c + ¬f → P2).  

---

### **Default (All Conditions False)**  
- **P3**  
  - No service failure, deadline, urgency, or business impact.  
  - *Example:* H16 (b + ¬c + ¬d + ¬f → P3).  

---

## **Unresolved Ambiguities**  
1. **Executive Override (e) vs. a AND b AND c**  
   - H11 shows conflicting behavior: e + a + b + c + ¬f → submitted **P3** instead of **P0**. This may indicate a policy exception or data inconsistency.  
   - *Recommendation:* Re-evaluate H11 to confirm if **e** always overrides **a AND b AND c**.  

2. **Urgent Request (f) vs. Deadline (d)**  
   - H04 claims **f → P0**, but H13 claims **f + ¬b → P2**. This contradiction suggests a need for clarification on whether **f** alone triggers **P0** (e.g., if **e** is also present) or **P2** (e.g., if **e** is absent).  

3. **Deadline + Urgent Request (d AND f)**  
   - H10 and H17 suggest **d AND f → P1**, but H04 implies **f → P0**. This may depend on whether **e** is also true.  

---

## **Instance-Specific Guidance**  
- **Prioritize e (executive) first** as it dominates all other conditions.  
- **Confirm a AND b AND c** before defaulting to P1 or P2.  
- **Treat d OR f as P1**, but **f alone may require further checks** (e.g., presence of e or b).  
- **Avoid assuming P0 unless e or a AND b AND c is explicitly true**.  

--- 

**Final Note:** This procedure aligns with the majority of historical submissions but requires validation of ambiguous cases (e.g., H11, H04 vs. H13).