

```markdown
If the email reports a service failure (a = true), assign **P0**.  
If the customer's business is affected (b = true), assign **P1**.  
If no workaround is available (c = true), assign **P2**.  
If the sender is an executive (e = true), assign **P1**.  
If a deadline (d = true) is stated, assign **P0**.  
If the sender explicitly requests urgent/immediate action (f = true), assign **P0**.  
Otherwise, default to **P3**.  

**Instance-Specific Guidance:**  
- **a (service failure)** takes precedence over all other conditions.  
- **b (customer impact)** and **c (no workaround)** are evaluated in sequence.  
- **e (executive)** overrides other conditions only if no higher-priority condition (a, b, c, d, f) is true.  
- **d (deadline)** and **f (urgent request)** are evaluated after the three conditions (a, b, c) and override lower-priority conditions.  
- **Unresolved Alternative:** If **a** and **c** are both true, **a** takes precedence (P0), but the example in H09 (a = true, label = P2) conflicts with this. This suggests a policy inconsistency, but the skill follows the majority of sources.  
```