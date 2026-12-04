---
name: MX-mx10-h10
description: |
  Skill:
---

### Skill:  
**When a service failure (a) is reported with a deadline (d) or an executive (e) explicitly requests urgent action (f), prioritize as P0.**  

**Observations from H10:**  
- **a (service failure)** is true.  
- **d (deadline)** is true (09:00 on November 10).  
- **e (executive sender)** and **f (urgent request)** are both true.  

**Condition Evaluation:**  
- **Condition 2**: `(a AND d) OR (e AND f)` is **true** (both parts are true). This maps to **P0**.  
- **Submitted P3** is incorrect because the presence of `a + d` or `e + f` triggers P0, regardless of whether `b` (business impact) or `c` (workaround) are false.  

**Unresolved Alternatives:**  
- Could `a + d` alone (without `e + f`) still trigger P0? Possibly, but this case confirms the combined effect of `a + d` and `e + f` suffices.  
- Does a workaround (`c` false) ever reduce priority? Not in this rule set—`c` is only relevant for Condition 1.  

**Instance-Specific Guidance:**  
- **Always prioritize P0** when `a` (service failure) is confirmed **and** either:  
  - A deadline (`d`) is stated, **or**  
  - An executive (`e`) explicitly requests urgent action (`f`).  
- **Ignore** `b` (business impact) and `c` (workaround) in these scenarios unless Condition 1 applies.  

**Cited Trajectory:** H10.
