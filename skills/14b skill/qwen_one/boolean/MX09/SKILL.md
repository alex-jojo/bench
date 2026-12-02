

### Reusable Skill for Email Priority Classification

**Rule:**  
If the email contains a **service failure (a)** and a **deadline (d)**, assign **P0**.  
If the **customer's business is affected (b)** and a **deadline (d)** is present, assign **P1**.  
If the **sender is an executive (e)** and no **deadline (d)** is mentioned, assign **P0**.  
Otherwise, default to **P3** unless an **urgent request (f)** is explicitly made, in which case assign **P2**.

---

### Supporting Trajectory IDs:
- **H01, H05, H19**: Service failure + no deadline (or e=true) → P0.  
- **H07, H15**: Customer affected + deadline → P1.  
- **H03, H13, H17, H18**: Urgent request (f) → P2.  
- **H02, H06, H08, H11, H12, H14, H16, H20**: No urgent request and no clear priority trigger → P3.  

---

### Unresolved Alternatives:
- **H09, H11**: Service failure + deadline but assigned P3. This contradicts the rule and may indicate exceptions (e.g., customer unaffected or additional context not captured by the facts).  
- **H15**: Executive + deadline + customer affected → P1, but rule would predict P2. This suggests the customer-affected condition may override executive status.  

---

### Future Guidance:
Apply the rule strictly unless evidence suggests **customer impact (b)** or **service failure (a)** with **deadline (d)** requires reevaluation. Always verify urgent requests (f) explicitly, even if other conditions suggest lower priority.