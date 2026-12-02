

### Skill for Priority Labeling

**Rule:**  
Assign priority based on these conditions in order:  
1. **If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c), assign P0.**  
2. **If the sender explicitly asks for urgent action (f) and a deadline is stated (d), assign P0 if the customer's business is not affected (¬b), otherwise assign P1.**  
3. **If the sender explicitly asks for urgent action (f), assign P1.**  
4. **Default to P3 if none of the above apply.**

**Supporting Trajectories:**  
- **H02, H06, H18:** (a ∧ b ∧ c) → P0 (correct).  
- **H07, H13:** (d ∧ f ∧ ¬b) → P0 (correct).  
- **H03, H19:** (d ∧ f ∧ b) → P1 (correct).  
- **H11, H16:** (d ∧ ¬f) → P2 (correct).  
- **H08, H17, H20:** (¬a ∧ ¬b ∧ c ∧ ¬d ∧ ¬f) → P3 (correct).  

**Unresolved Alternatives:**  
- **When (d ∧ f) is true but b is ambiguous (e.g., unclear if customer is blocked),** the rule assumes ¬b (customer not blocked) unless explicitly stated.  
- **If (a ∧ b ∧ c) is true but no deadline or urgent action is requested,** the rule defaults to P0, but this may conflict with cases where urgency is implied by service failure.