---
name: multi-select-ol05-r07
description: |
  Provisional Skill for Onboarding Work Order Selection
---

### Provisional Skill for Onboarding Work Order Selection

**Supported Rules from Observations:**
1. **Section `c` (Training schedule)** is added when `cohort_training` is **true**.  
   - *Evidence:* The employee attends cohort training (`cohort_training: true`), and section `c` was added and rewarded.

2. **Section `d` (Equipment handover)** is added when `company_equipment` is **true**.  
   - *Evidence:* The company issues equipment (`company_equipment: true`), and section `d` was added and rewarded.

3. **Section `a` (Appointment)** is added as part of standard onboarding, regardless of specific facts.  
   - *Evidence:* Section `a` was added and rewarded, but no explicit fact directly links it to this instance.

**Unresolved Alternatives:**
- **Section `e` (Relocation support)** was **not** added despite `support_requested: true` and `cross_city_move: true`. This suggests the policy may not require `e` for relocation support, or additional conditions apply (e.g., eligibility criteria not captured in the facts).  
- **Sections `f` (Remote access), `x` (Referral award), and `y` (Anniversary benefit)** were added without clear fact-based justification. These may be part of a standard onboarding template or depend on unstated rules.

**Untested Possibilities:**
- Whether `e` is required for `support_requested: true` and `cross_city_move: true` remains unconfirmed (evidence rules out this case but does not establish a general rule).
- Whether `f`, `x`, or `y` depend on unstated facts (e.g., `normally_remote`, referral status, or anniversary eligibility).

**Key Limitation:**  
A single example cannot establish *always* or *never* rules. For instance, `section f` was added despite `normally_remote: false`, but this does not confirm if it is always required or conditionally applied. Alternative explanations (e.g., policy overrides, standard templates) remain plausible.
