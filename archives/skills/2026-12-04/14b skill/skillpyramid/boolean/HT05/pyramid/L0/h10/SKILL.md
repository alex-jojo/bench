---
name: HT-ht05-h10
description: |
  **Skill Induction:**
---

**Skill Induction:**
- **Observations:** For H10, the lead guest travels alone (¬f), has visited before (¬e), arrives after 22:00 (d), stays 3+ nights (c), and the first meeting starts at 09:30 (¬a). The final intercity leg is a flight (¬b).
- **Condition Mapping:** The three ordered conditions are likely **c (true)**, **d (true)**, and **e (false)**. Since **c** is true first, the hotel is determined by this condition. The submitted label "Qinglan Hotel" is incorrect, implying that **c** maps to a different hotel (e.g., "Songting Hotel").
- **Unresolved Alternatives:** The exact mapping of conditions to hotels remains ambiguous without explicit rules. However, **c** (three nights) likely prioritizes hotels with extended stay benefits, ruling out "Qinglan Hotel" in this case. Default logic applies if all conditions fail, but here **c** is true. 

**Instance-Specific Guidance:**  
When **c** is true (≥3 nights), prioritize hotels with extended stay benefits (e.g., "Songting Hotel"). Avoid "Qinglan Hotel" for such cases. Confirm condition mappings with explicit rules for future consistency.
