---
name: multi-select-ol02-r01
description: |
  Provisional Skill: Section Selection Based on Fact-Driven Policy
---

### Provisional Skill: Section Selection Based on Fact-Driven Policy

**Supported Rules:**
- **Section "a" (Appointment)** is required when a new employee starts, regardless of other factors. The initial reward confirms this.
- **Section "f" (Remote access)** is required if `normally_remote` is true (employee works remotely). This aligns with the fact `normally_remote = true`.
- **Section "e" (Relocation support)** is **not required** when `support_requested = false`, even if `cross_city_move = true`. Adding "e" was incorrect and earned no reward.
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are unrelated to the provided facts and were added erroneously, contributing to task failure.

**Unresolved Alternatives:**
- The policy does not explicitly clarify whether `company_equipment = false` or `cohort_training = false` affects any section. No evidence links these facts to catalog entries.
- The inclusion of "f" (Remote access) is inferred from `normally_remote = true`, but the policy does not explicitly state this dependency. Alternative explanations (e.g., "f" being a default) remain possible.

**Evidence Cited:**
- Trajectory `R01` shows "a" was rewarded (correct), while "e," "x," and "y" were not. The final draft included irrelevant sections, causing task failure.
- Facts: `cross_city_move = true`, `support_requested = false`, `normally_remote = true`, `company_equipment = false`, `cohort_training = false`.

**Conclusion:** Only include sections directly tied to factual conditions (e.g., "a" for onboarding, "f" for remote work). Avoid assumptions or unrelated entries like "x" and "y."
