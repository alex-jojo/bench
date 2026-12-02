

### Reusable Skill for Email Priority Classification

**Rule:**  
The priority is determined by the following ordered conditions, evaluated in sequence:  

1. **P0** if the email contains a **service failure (a)**, **customer's business is affected (b)**, and the **sender explicitly asks for urgent action (f)**.  
   - *Example:* H03 (a, b, f) → P0. H09 (a, b, f) → P0.  

2. **P1** if the email contains a **service failure (a)**, **customer's business is affected (b)**, and **no workaround is available (c)**, **OR** the **sender is an executive (e)** and the email has a **deadline (d)**.  
   - *Example:* H11 (a, d, e) → P1. H17 (b, e, f) → P1.  

3. **P2** if the email has a **deadline (d)** and **no urgent action requested (f)**, **OR** the **sender is an executive (e)** and the customer's business is **not affected (b)**.  
   - *Example:* H05 (d, e) → P2. H19 (d, e) → P2.  

**Default:**  
If none of the above conditions apply, assign **P3**.  

---

### Key Observations:  
- **P0** is reserved for **critical scenarios** where the service is failing, the customer is blocked, and **urgent action is explicitly requested** (even if the sender is not an executive).  
- **P1** applies when the service is failing, the customer is blocked, and no workaround exists **OR** when an executive sets a deadline.  
- **P2** is used for deadlines without urgency, or executive requests with no business impact.  
- **P3** is the default for non-urgent, non-critical cases.  

---

### Unresolved Alternatives:  
- Cases where the sender is an executive (e) but no deadline or urgency are present (e.g., H01) may require additional context to avoid misclassification.  
- Ambiguity arises when multiple conditions overlap (e.g., a deadline + urgency + executive role). Prioritization may depend on the **explicit urgency request (f)** overriding other factors.  

**Supporting Trajectory IDs:** H01, H03, H05, H09, H11, H17, H19.