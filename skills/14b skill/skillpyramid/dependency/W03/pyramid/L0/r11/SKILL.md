---
name: dependency-w03-r11
description: |
  Provisional Skill: Core Treatment Precedence for Core Formation
---

### Provisional Skill: Core Treatment Precedence for Core Formation

**Established Rules:**
- The `form_core` operation requires the `output:treat_core` as a prerequisite. This is inferred from the failure at step 4, where attempting `form_core` without prior `treat_core` processing resulted in irreversible scrapping due to "missing_processing_prerequisite."
- The `treat_core` operation must be completed before `form_core` can succeed, as the trajectory shows that `treat_core` was never executed, and its output was absent when `form_core` was attempted.

**Untested Possibility:**
- Whether `form_core` could be completed with alternative prerequisites (e.g., if `treat_core` is not strictly required). However, the evidence explicitly rules out success without `treat_core` in this instance.

**Alternative Explanations Preserved:**
- The system does not confirm whether `treat_core` is universally required for `form_core` or if other dependencies (e.g., `calibrate_bench`, `tune_unit`) might indirectly satisfy it. This instance only confirms a failure when `treat_core` was missing.
