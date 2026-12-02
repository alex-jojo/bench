

```markdown
## Skill: Priority Determination for Email Classification

**Conditions and Priority Mapping:**
1. **Condition 1 (a):** Service failure → **P0**  
   - If the email reports a service failure (a), prioritize **P0** regardless of other conditions.  
2. **Condition 2 (b OR c):** Customer affected OR no workaround → **P1**  
   - If the customer's business is blocked (b) or no workaround exists (c), prioritize **P1**.  
3. **Condition 3 (d OR e OR f):** Deadline, executive sender, or urgent request → **P2**  
   - If a deadline (d), executive sender (e), or explicit urgent request (f) is present, prioritize **P2**.  
4. **Default:** No conditions met → **P3**  

**Evaluation Order:**  
Evaluate conditions in the order above. The first true condition determines the priority. If all conditions are false, default to **P3**.  

**Instance-Specific Guidance:**  
- **Executive senders (e)** and **explicit urgency (f)** are strong signals for higher priority but are secondary to **service failures (a)** and **customer impact (b)**.  
- **Deadlines (d)** alone may not override **customer impact (b)** if both are true (e.g., H05).  
- **No workaround (c)** alone may not justify **P1** unless combined with **customer impact (b)**.  

**Unresolved Alternatives:**  
- Conflicts arise when **executive status (e)** or **urgent requests (f)** override other conditions (e.g., H03, H08). Clarify whether **executives (e)** or **urgent requests (f)** map to **P0** or **P2** in the policy.  
- Ambiguity exists in how **deadlines (d)** interact with **customer impact (b)** or **no workaround (c)**. Further testing is needed to resolve precedence rules.  

**Label:**  
Apply the above conditions in order to determine the priority for the email.
```