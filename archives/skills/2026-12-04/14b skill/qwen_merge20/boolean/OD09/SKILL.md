

### **Decision Procedure for Promotion Selection**

**Instance-Specific Guidance:**  
When all six facts (a, b, c, d, e, f) are true, **prioritize the condition `a AND b` (first order + membership)** first. This combination **unambiguously triggers "Double points"** and overrides all other conditions (e.g., `d AND e` for "Free shipping" or `f AND c` for "CNY 20 off"). 

**Key Conflicts Resolved:**  
- **H01** and **H20** both confirm that `a AND b` takes precedence over other conditions.  
- **H04** and **H05** explicitly state that `a AND b` triggers "Double points" regardless of other facts.  
- **H20** explicitly rules out "CNY 20 off" in this case due to the priority of `a AND b`.  

**Unresolved Alternatives:**  
- No explicit rule defines the exact order of evaluation for conditions other than `a AND b` when it is false. However, in this case, `a AND b` is true and resolves the promotion definitively.  

---

### **Final Decision:**  
**Promotion Applied:** `Double points`  

**Rationale:**  
- **Condition 1:** `a AND b` (first order + membership) is true → triggers **"Double points"**.  
- **Condition 2:** `d AND e` (subtotal ≥ CNY 200 + store-brand item) is true but **overridden** by Condition 1.  
- **Condition 3:** `f AND c` (weekend + app) is true but **overridden** by Condition 1.  
- **Default:** Not applicable, as Condition 1 is true.  

**Conclusion:**  
The correct promotion is **"Double points"**, as `a AND b` takes precedence over all other conditions.