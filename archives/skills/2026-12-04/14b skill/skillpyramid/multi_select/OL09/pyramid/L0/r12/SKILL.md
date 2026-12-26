---
name: multi-select-ol09-r12
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
- **Sections `a`, `b`, `d`, and `f` are required** when:
  - `company_equipment` is **true** (equipment issued).
  - `normally_remote` is **true** (remote work).
  - `cross_city_move` is **false** (no relocation).
  - `support_requested` is **false** (no relocation support requested).
  - `cohort_training` is **false** (no training attendance).

**Evidence:**
- In trajectory **R12**, the final draft included sections `a`, `b`, `d`, and `f` with correct fields (rewarded steps). The work order had `company_equipment: true`, `normally_remote: true`, and other flags false. This aligns with the observed inclusion of these sections.
- **Excluded sections** (e.g., relocation-related or training sections) were not written, consistent with `cross_city_move: false` and `cohort_training: false`.

**Unresolved Alternatives:**
- **Untested possibilities:** Whether sections for `company_equipment` (e.g., equipment details) or `benefit_name` (e.g., book voucher) are required under different flag combinations (e.g., if `company_equipment: false` or `normally_remote: false`).
- **Alternative explanations:** The policy might tie section inclusion to field presence in the work order (e.g., `access_slot` exists → section `f` is required), but the policy explicitly states rules depend on the five attributes, not field presence alone.

**Caveat:** A single example cannot confirm always/never rules. Further episodes are needed to validate these patterns.
