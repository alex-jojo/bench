---
name: HT-ht02-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a meeting starts before 09:00 on the morning after check-in **AND** the booking covers 3 consecutive nights, choose **Songting Hotel**. This is supported by trajectory H02, where `a` (meeting at 08:59) and `c` (3 nights) are true, but the incorrect submission chose Qinglan Hotel (the default). The error likely stemmed from prioritizing the default over the first valid condition.  

**Unresolved Alternatives:**  
- The mapping of conditions to hotels (e.g., whether `b` or `f` would trigger a different hotel) remains unclear without explicit rules.  
- The exact structure of the three ordered conditions is not fully determined, though `a AND c` appears critical.  

**Instance-Specific Guidance:**  
Prioritize conditions that combine `a` (early meeting) and `c` (3+ nights) first. Avoid defaulting unless all three conditions are explicitly false.
