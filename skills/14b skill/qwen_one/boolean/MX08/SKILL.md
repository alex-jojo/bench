

### Reusable Skill for Email Priority Assignment

**Priority Rules Based on Observations:**

1. **P0 (Most Urgent):**  
   - **Condition:** `a AND c` (Service failure AND no workaround available).  
   - **Example:** H07 (service failed, no workaround) → P0; H15 (service failed, no workaround) → P0.  
   - **Exception:** H11 (service failed, no workaround, deadline) → P1 (contradicts this rule, but likely a special case or misclassification).

2. **P1 (Urgent):**  
   - **Condition:** `c AND d` (No workaround AND deadline specified).  
   - **Example:** H04 (no workaround, deadline) → P1 (user submitted P0, incorrect); H11 (no workaround, deadline) → P1.  
   - **Note:** This applies when `a` is false (no service failure) or when `a` is true but `b` is false (customer unaffected).

3. **P2 (Moderate Urgency):**  
   - **Condition:** `e OR f` (Sender is executive OR explicitly requests urgent action).  
   - **Example:** H01 (executive, no urgent request) → P3 (default); H19 (urgent request) → P2.  

4. **Default (P3):**  
   - **Condition:** None of the above apply.  
   - **Example:** H01 (no service failure, no deadline, no urgent request) → P3.  

---

### Unresolved Alternatives:
- **H11** (service failed, no workaround, deadline, executive, urgent request) was labeled **P1**, but the rule `a AND c` would suggest **P0**. This discrepancy may indicate that deadlines or executive involvement override `a AND c` in some cases, but no clear pattern exists in the data to confirm this.  
- **H06** (service failed, no workaround, deadline, urgent request) was submitted as **P3** (incorrect), suggesting the correct answer might be **P0**, but this conflicts with the `c AND d` rule for P1.  

---

### Guidance for Future Cases:
- **Always check for `a AND c` first** (service failure + no workaround) → **P0**.  
- If `a AND c` is false, check for **`c AND d`** (no workaround + deadline) → **P1**.  
- If neither applies, check for **`e OR f`** (executive or urgent request) → **P2**.  
- Otherwise, assign **P3**.  

Use this rule unless conflicting data suggests otherwise (e.g., H11).