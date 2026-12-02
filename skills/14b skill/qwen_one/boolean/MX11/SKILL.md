

### Skill: Determine Email Priority Based on Key Conditions

**Rule:**  
Evaluate the email against the following three conditions in order, and assign the first matching priority. If none match, use **P3** as the default.

---

#### **Condition 1 (P0):**  
If **(a AND b AND c) OR (a AND b AND d)**  
- **a** = Service failure  
- **b** = Customer's business affected  
- **c** = No workaround  
- **d** = Deadline stated  

**Example Matches:**  
- **H05** (a, b, c, no d → P2, but rule doesn't trigger)  
- **H11** (a, b, c, d → P0 expected, but correct label was P3 → exception)  

---

#### **Condition 2 (P1):**  
If **(b AND c) OR (b AND d)**  
- **b** = Customer's business affected  
- **c** = No workaround  
- **d** = Deadline stated  

**Example Matches:**  
- **H03** (b, c → P1 expected, but correct label was P3 → exception)  
- **H04** (b, c, d → P1 expected, but correct label was P2 → exception)  

---

#### **Condition 3 (P2):**  
If **(c AND d) OR (e AND f)**  
- **c** = No workaround  
- **d** = Deadline stated  
- **e** = Sender is an executive  
- **f** = Urgent action requested  

**Example Matches:**  
- **H01** (e, f → P2) ✅  
- **H08** (e, f → P2 expected, but submitted P0 → exception)  
- **H13** (e, f → P2 expected, but correct label was P1 → exception)  

---

### **Default (P3):**  
If **none of the above** apply.  

**Examples:**  
- **H02** (no a, b, c, d, or e/f → P3) ✅  
- **H03** (b, c, e, f → P2 expected, but correct label was P3 → exception)  
- **H11** (a, b, c, d → P0 expected, but correct label was P3 → exception)  

---

### **Unresolved Alternatives:**  
- **Condition 1** (P0) and **Condition 2** (P1) may not fully capture urgency when **e** (executive) and **f** (urgent) are present without **a** or **b**.  
- **H03, H04, H11** show exceptions where expected rules did not align with correct labels, suggesting potential refinements or edge cases in the policy.  

**Recommendation:**  
Double-check if **e** and **f** alone (without **a** or **b**) should override lower-priority conditions.