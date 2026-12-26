---
name: multi-select-ol11-r13
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Observations:**

1. **Appointment (a) and Onboarding Contact (b) are always required.**  
   - These were rewarded in the first two steps (R13, steps 1 and 2), indicating they are mandatory regardless of other conditions.

2. **Relocation Support (e) is required when `support_requested = true` and `cross_city_move = true`.**  
   - The employee explicitly requested relocation support and is moving from another city (R13, initial.request). However, section **e** was never added in the trajectory, leading to task failure. This is a **confirmed requirement** based on the facts.

3. **Training Schedule (c) is required when `cohort_training = true`.**  
   - The employee attends cohort training (R13, initial.request), so **c** should be included. However, it was added but not rewarded (R13, step 4), suggesting it may be **conditionally required** or the reward logic was misaligned. This remains **unresolved** due to conflicting feedback.

4. **Remote Access (f) is required when `normally_remote = true`.**  
   - The employee works remotely, but **f** was never added. This is an **untested possibility** (evidence does not rule it out) and likely a missing section.

5. **Equipment Handover (d) is not required when `company_equipment = false`.**  
   - The company does not issue equipment (R13, initial.request), yet **d** was added and rewarded 0 (R13, step 3). This confirms **d is excluded** under these conditions.

6. **Referral Award (x) and Anniversary Benefit (y) are unrelated to the given facts.**  
   - These were added but not rewarded (R13, steps 5 and 6), indicating they are **never required** for this scenario.

---

**Unresolved Cases:**  
- The reward for **Training Schedule (c)** was 0 despite being logically required. This may indicate a policy edge case or a misalignment in reward logic.  
- **Remote Access (f)** is not explicitly ruled out by the evidence but was omitted, suggesting it may be conditionally required or overlooked.

**Conclusion:**  
Include **a, b, e, c, f** (based on confirmed facts). Exclude **d, x, y**. The failure in R13 stemmed from missing **e** and **f** and including **d, x, y**.
