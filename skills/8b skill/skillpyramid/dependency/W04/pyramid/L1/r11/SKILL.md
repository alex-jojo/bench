---
name: dependency-w04-r11
description: |
  Skill: Form Core Requires Calibrated Fixture and Core Preparation Sequence
---

### Skill: Form Core Requires Calibrated Fixture and Core Preparation Sequence  
**Supported Rules:**  
- `form_core` requires the `calibrate_bench` output (already present in starting stock) and the completion of the core preparation sequence (`treat_core` → `form_core`).  
- The terminal failure indicates a **missing_processing_prerequisite** for `form_core`, ruling out its direct use without additional steps.  
- Independent operations like `tune_unit` (executed in step 2) may be unrelated but do not substitute for required inputs.  

**Observations:**  
- The workpiece was scrapped after step 4 due to a prerequisite failure for `form_core`, despite `calibrate_bench` being available.  
- `tune_unit` was completed but did not resolve the dependency for `form_core`.  

**Unresolved Cases:**  
- The exact prerequisites for `form_core` are not explicitly stated in the tool description, leaving ambiguity about required inputs beyond `calibrate_bench`.  
- Alternative explanations: `form_core` may depend on `shape_joint`, `treat_core`, or other unexecuted steps (e.g., `assemble_unit`).  

**Applicability:**  
- Use `form_core` only after confirming all implied dependencies (e.g., calibration, shaping, or treatment steps) are fulfilled.  
- Avoid executing `form_core` in isolation if `calibrate_bench` is the only known prerequisite.  

**Citation:**  
- Step 4 failure: `form_core` was attempted with `calibrate_bench` present but failed due to missing prerequisites.  
- Step 2: `tune_unit` completed but did not satisfy `form_core`'s requirements.

## Workflow  
1. [reuse skill: core-preparation-sequence | when: core requires treatment and formation | provides: output:treat_core, output:form_core]  
2. Execute `tune_unit` to produce `output:tune_unit`.  
3. Confirm both `output:form_core` and `output:tune_unit` are available via `inspect` before proceeding.  

## Constraints / Guardrails  
- Cannot execute `form_core` without completing the core preparation sequence.  
- Reusing the sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.
