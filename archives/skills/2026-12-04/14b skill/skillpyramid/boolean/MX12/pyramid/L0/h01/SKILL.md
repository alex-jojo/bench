---
name: MX-mx12-h01
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
The email contains a deadline (d: true) and an explicit request for urgency (f: true), but the sender is not an executive (e: false), no service failure (a: false), no business impact (b: false), and a workaround is available (c: false). Despite these urgency signals, the priority was correctly labeled as **P3**.

**Provisional Skill:**  
> **If none of the following are true:**  
> 1. Service failure AND business impact (a AND b)  
> 2. No workaround AND deadline (c AND d)  
> 3. Executive sender AND urgency request (e AND f)  
> **Then default to P3.**  

**Supporting Trajectory IDs:**  
- H01 (example where all three conditions are false, leading to P3).  

**Unresolved Alternatives:**  
- It is unclear whether urgency (f) alone or deadlines (d) without specific conditions could elevate priority. Further data would clarify if urgency (f) without executive status (e) should trigger a higher priority.
