---
name: multi-select-ol11-r16
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Add "Appointment" (a)** when `cross_city_move` is **true** (employee moves from another city). Observed in this case (R16, step 1).
- **Add "Training schedule" (c)** when `cohort_training` is **false** (employee does not attend cohort training). Confirmed here (R16, step 2).
- **Add "Remote access" (f)** when `normally_remote` is **false** (employee usually works on-site). Applied in this instance (R16, step 3).

**Unresolved Alternatives:**
- **"Anniversary benefit" (y)** was included (R16, step 4), but its inclusion is not directly tied to the five defined facts. No evidence links it to the provided attributes (e.g., start date, equipment, or relocation status).
- **"Equipment handover" (d)** was not added, despite `company_equipment` being **true**. This may indicate a policy exception or an untested condition.

**Excluded Possibilities:**
- **"Relocation support" (e)** is **not required** when `support_requested` is **false**, even if `cross_city_move` is **true**. The evidence rules this out (no addition of e in R16).

**Limitations:**
- A single example cannot establish universal rules. For instance, `normally_remote` being **false** led to "Remote access" (f), but this may not apply universally. Alternative explanations (e.g., role-specific needs) remain plausible.
