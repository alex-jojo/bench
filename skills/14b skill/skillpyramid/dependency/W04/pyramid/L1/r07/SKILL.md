---
name: dependency-w04-r07
description: |
  Direct Tuning-Station Output Production with Core-Processing Reuse
---

### Direct Tuning-Station Output Production with Core-Processing Reuse

**Supported Rules & Applicability**  
- **Observation**: When the target is to produce `output:tune_unit` and the `output:calibrate_bench` is already present in the starting stock, executing `tune_unit` directly achieves the goal without intermediate steps.  
- **Evidence**: In trajectory R07, `tune_unit` succeeded immediately after inspection, confirming `output:calibrate_bench` was available. No other operations (e.g., `form_core`, `treat_core`) were required.  
- **Resource Use**: Consumed 1 work unit (from 24 → 23) and 1 call (total 4 calls, but optimal minimum was 2).  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: No need for joint-shaping/activation (`shape_joint`, `activate_joint`) or assembly/packaging steps in this specific case.  
- **Untested**: Whether `output:calibrate_bench` is a strict prerequisite for `tune_unit` (not explicitly stated in tool dependencies).  

**Alternative Explanations**  
- The success might depend on unobserved dependencies (e.g., `calibrate_bench` being a hidden input for `tune_unit`).  
- Other trajectories might require additional steps if starting stock lacks `calibrate_bench` or if the target involves composite outputs.  
- [reuse skill: core-processing | when: core outputs required for downstream operations | provides: foundational `output:form_core` and `output:treat_core`]

**Preservation of Flexibility**  
This rule applies only to cases where `output:calibrate_bench` is pre-present and the target is `output:tune_unit`. Further testing is needed to confirm generalizability.
