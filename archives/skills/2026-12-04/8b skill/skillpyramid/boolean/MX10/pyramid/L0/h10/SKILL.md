---
name: MX-mx10-h10
description: |
  **Skill:**
---

**Skill:**  
When an email includes a stated deadline (d) **and** the sender is an executive (e), the priority is **P0**, regardless of other factors like service failure (a) or customer impact (b). This is because the combination of a deadline and executive involvement triggers the second condition (d AND e), which overrides other considerations.  

**Observations:**  
- **d** (deadline) and **e** (executive) are true, satisfying condition 2 → **P0**.  
- **f** (urgent request) is also true, but it is irrelevant here since condition 2 is already met.  
- **a** (service failure) is true, but it does not override condition 2.  
- **b** (customer impact) is false, and **c** (workaround) is false, but these are not part of the priority logic in this case.  

**Unresolved Alternative:**  
The proximity of the deadline (November 10 at 09:00) might influence urgency, but the policy explicitly treats any stated deadline as critical, so **P0** remains valid.  

**Guidance:**  
Prioritize **P0** when both a deadline and an executive sender are present. Avoid defaulting to **P3** unless all conditions (a, b, c, f) are false.
