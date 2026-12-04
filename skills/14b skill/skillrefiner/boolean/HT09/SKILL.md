---
name: hotel-booking
description: Choose a hotel for a company business trip based on explicit condition-to-hotel mappings and strict evaluation order.

## Booking Procedure
1. Evaluate conditions in the exact sequence: a → b → c → d → e → f.
2. Select the hotel corresponding to the **first true condition** encountered. If all are false, use the default.
3. **Condition-to-hotel mappings**:
   - If **a** is true → **Songting Hotel**
   - If **d** is true → **Qinglan Hotel**
   - If **e** is true → **Yunbo Hotel**
   - Default (all false) → **Hechuan Hotel**

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.
---

**Strict Evaluation Rules**:
- Stop at the first true condition; do not re-evaluate subsequent conditions.
- Do not combine or override conditions based on overlapping truths.
- Map conditions to hotels **exclusively** as per the above rules, regardless of other factors.