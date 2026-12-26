---
name: multi-select-ol02-r08
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
- **Section d ("Equipment handover") is required when `company_equipment` is true** (observed in trajectory R08, where `company_equipment = true` but section d was unselected, leading to task failure). This establishes a **mandatory inclusion** for d under this condition.
- **Section e ("Relocation support") is excluded when `support_requested` is false** (trajectory R08 included e despite `support_requested = false`, which was later rejected by the system). This confirms e is **never required** in this scenario.
- **Sections x ("Referral award") and y ("Anniversary benefit") are unrelated to the provided facts** (trajectory R08 added x and y, earning 0 reward, indicating they are **never required** for this case).

**Unresolved Alternatives:**
- **Section a ("Appointment")** was included in trajectory R08 and rewarded, but no explicit policy links it to the given facts. Its inclusion may be **context-dependent** or part of a default template.
- **Section f ("Remote access")** was included and rewarded when `normally_remote = true`, suggesting it is **required** under this condition. However, this is inferred from the reward, not explicit policy.

**Untested Possibilities:**
- **Sections b ("Onboarding contact") and c ("Training schedule")** were not tested in trajectory R08. Their applicability remains **unresolved** due to lack of evidence. For example, `cohort_training = false` might exclude c, but this is not confirmed.

**Actionable Rule:**
Always include **section d** when `company_equipment = true`. Exclude **section e** when `support_requested = false`. Avoid **sections x and y** unless explicitly tied to referral or anniversary policies. Test **sections b and c** with additional evidence.
