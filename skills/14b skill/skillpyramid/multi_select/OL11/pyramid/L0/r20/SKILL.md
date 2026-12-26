---
name: multi-select-ol11-r20
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation support (e)** is included when **support_requested** is true (observed in this case; reward granted for adding e).
- **Appointment (a)** was added in this instance, but the evidence does not definitively link it to any specific fact. Its inclusion may depend on unstated policy or contextual factors (e.g., the start date mentioned in the request).
- **Referral award (x)** was added, but no fact directly justifies this (e.g., no mention of a referral). This may indicate a policy dependency not captured by the provided facts or an alternative explanation (e.g., cohort training or other unstated conditions).

**Unresolved Alternatives:**
- **Training schedule (c)** was not added, though **cohort_training** is true. This may suggest that c is not always required, or that other conditions (e.g., cross_city_move) override it.
- **Remote access (f)** and **equipment handover (d)** were excluded, consistent with **normally_remote** and **company_equipment** being false, respectively.

**Excluded Possibilities:**
- **Anniversary benefit (y)** and **onboarding contact (b)** were not added, and no facts suggest their relevance here.

**Caveat:** A single example cannot establish universal rules. For instance, while e is clearly tied to support_requested, a and x may depend on unstated policies or additional facts not included in this trajectory.
