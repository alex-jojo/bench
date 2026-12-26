

**Skill for Email Priority Determination**

**Guidance:**  
The priority is determined by evaluating the following conditions in order, with the first true condition dictating the priority. If none are met, use the default (P3).  

1. **P0 (Urgent Service Failure + Customer Impact + Deadline):**  
   - If the email **reports a service failure** (a) **and** the customer's business is **affected** (b) **and** a **deadline** (d) is stated.  
   - Example: H11 (service failed, customer blocked, deadline) → P0.  

2. **P1 (Customer Impact + Deadline or Executive Involvement):**  
   - If the customer's business is **affected** (b) **and** a **deadline** (d) is stated **or** the sender is an **executive** (e) **and** no workaround (c) exists.  
   - Example: H07 (service failed, customer blocked, no workaround, deadline) → P1.  

3. **P2 (No Workaround + Executive Involvement or Customer Impact):**  
   - If **no workaround** (c) exists **and** the sender is an **executive** (e) **or** the customer's business is **affected** (b).  
   - Example: H03 (no workaround, customer unaffected, executive) → P1 (conflict resolved via H03's feedback).  

**Unresolved Alternatives:**  
- **Condition Overlap:** Cases like H03 (no deadline, customer unaffected, but executive and no workaround) require further clarification on whether "customer impact" (b) is required for P2.  
- **Urgent Requests (f):** H05 and H19 show urgent requests (f) leading to P3, but the exact interaction with deadlines (d) and customer impact (b) remains ambiguous.  

**Instance-Specific Notes:**  
- Prioritize deadlines (d) and customer impact (b) over executive involvement (e) for higher urgency.  
- Resolve conflicts by checking if deadlines (d) override other conditions (e.g., H07 vs. H11).  

**Rule Summary:**  
1. **P0** if (a ∧ b ∧ d)  
2. **P1** if (b ∧ d) ∨ (e ∧ c)  
3. **P2** if (c ∧ e) ∨ (b)  
4. **P3** (default) otherwise.  

**Example Application:**  
- H05 (no deadline, customer blocked, urgent): (b ∧ f) → P3 (correct).  
- H17 (service failed, customer blocked, deadline, workaround): (a ∧ b ∧ d) → P0 (correct).