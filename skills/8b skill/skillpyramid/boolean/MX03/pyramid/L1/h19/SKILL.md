---
name: mx-mx03-h19
description: |
  Skill: Urgent Action Requests (f) Override Other Conditions
---

```markdown
## Skill: Urgent Action Requests (f) Override Other Conditions

**Observations:**  
- The email explicitly states "This is urgent. Please act immediately..." (condition f).  
- The sender is an executive (condition e).  
- A deadline is stated (condition d).  

**Established:**  
- Condition f is true, and it is the first true condition in the evaluation order.  
- The presence of condition f directly maps to **P0** priority.  

**Unresolved Alternatives:**  
- While conditions d (deadline) and e (executive sender) are also true, the priority is determined by the first true condition.  
- The deadline (d) could also justify P0, but the explicit urgency (f) takes precedence.  

**Guidance:**  
- When an email explicitly requests urgent or immediate action (f), prioritize as **P0** regardless of other conditions.  
- If f is absent, evaluate d (deadline) next.  
- Executive senders (e) may influence urgency but are secondary to f.  

[reuse skill: condition-evaluation-priority | when: f is true | provides: priority assignment]
