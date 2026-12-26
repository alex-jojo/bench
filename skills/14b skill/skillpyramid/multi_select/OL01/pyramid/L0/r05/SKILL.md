---
name: multi-select-ol01-r05
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation support (e)** is required when `support_requested` is true. The trajectory shows this fact was present (`support_requested: true`), but the draft **did not include** `e`, leading to task failure. This indicates **e is a required section** in this case.
- **Equipment handover (d)** is required when `company_equipment` is true. The draft **included** `d` (reward: 0), but this may be due to a policy nuance (e.g., `d` is always required, but the reward only triggers on first addition). However, the absence of a reward here does not rule out its necessity.
- **Referral award (x)** and **Anniversary benefit (y)** are **not required** here. The draft **included** these (reward: 0 for `x`, reward: 1 for `y`), but no facts justify their inclusion. This suggests they were **untested possibilities** that the evidence rules out.

**Unresolved Alternatives:**
- The inclusion of **Training schedule (c)** and **Remote access (f)** may depend on unstated policy rules. While `cohort_training` is false and `normally_remote` is false, the draft included `c` (reward: 1) and `f` (reward: 1), but these selections lack direct fact alignment. Alternative explanations (e.g., `c` for non-cohort training) remain possible.

**Cited Trajectory:**
- `R05` shows the draft failed due to **missing** `e` (required by `support_requested: true`) and **unneeded** `x`/`y`. The inclusion of `d` (equipment handover) aligns with `company_equipment: true`, though its reward (0) may reflect a policy edge case.

**Conclusion:**
Always include `e` when `support_requested` is true. Exclude `x`/`y` unless other facts explicitly justify them. Verify `d` and `c` against policy, as their necessity may hinge on unstated conditions.
