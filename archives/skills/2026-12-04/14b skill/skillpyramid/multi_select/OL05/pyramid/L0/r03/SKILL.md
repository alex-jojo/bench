---
name: multi-select-ol05-r03
description: |
  Provisional Skill for Onboarding Letter Composition
---

### Provisional Skill for Onboarding Letter Composition

**Observed Inclusion Rules:**
- Sections **a** (position/start date), **b** (contact info), **d** (handover method/date), and **f** (access slot) are **always required** in the draft, regardless of flag values. These were included in the successful attempt (trajectory R03) and align with standard onboarding fields.

**Conditional Exclusion Rules:**
- **Relocation support sections** (e.g., relocation contact/deadline) are **excluded** when `support_requested` is **false**, even if `cross_city_move` is true. This is confirmed by the absence of such sections in the final draft (R03), despite `cross_city_move: true`.

**Untested Possibilities:**
- The presence of `company_equipment: true` and `cohort_training: true` in R03 does **not** trigger inclusion of sections for equipment or training in this case. However, this does **not rule out** their inclusion under other flag combinations (e.g., if `normally_remote: true` or `support_requested: true`).

**Alternative Explanations:**
- The catalog may contain additional sections (e.g., for equipment or training) that are **not referenced** in this instance. The absence of such sections in R03 could reflect either conditional logic (e.g., only included if `support_requested: true`) or a catalog omission.

**Evidence Summary:**
- **Included:** a, b, d, f (always required).  
- **Excluded:** Relocation sections due to `support_requested: false`.  
- **Unresolved:** Equipment/training sections (no evidence of inclusion/exclusion in this case).  

This skill applies to future tasks with the same catalog and policy.
