---
name: multi-select-ol12-r04
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Appointment (a)** and **Onboarding contact (b)** are always required for new hires, regardless of specific conditions (evidenced by their inclusion in the successful draft).
2. **Relocation support (e)** is triggered by `cross_city_move = true`, even if `support_requested = false` (included in the draft despite no explicit request).
3. **Anniversary benefit (y)** is required when `cohort_training = true`, as the employee attended cohort training (though this connection is not explicitly stated in the policy).

**Applicability:**
- Sections `a` and `b` are mandatory in all cases.
- Section `e` applies when the employee moves cities (`cross_city_move = true`), overriding the absence of a relocation support request.
- Section `y` is included if the employee participates in cohort training (`cohort_training = true`), though this is not explicitly codified in the policy.

**Unresolved Cases:**
- The inclusion of **Anniversary benefit (y)** lacks direct factual justification (no mention of anniversaries in the request). This may reflect a hidden policy or an error in the trajectory, but it was accepted as correct in this instance. Alternative explanations (e.g., default inclusion for new hires) remain plausible but untested. 

**Observations:**
- Trajectory `R04` confirms that `a`, `b`, and `e` are valid under the given facts. The inclusion of `y` remains ambiguous but was rewarded, suggesting it may be a policy-driven default.
