---
name: dependency-w02-r15
description: |
  Enforces sequential processing with explicit input-output dependencies using validated prerequisite checks
---

### Provisional Skill: **Calibration as a Precondition for Assembly**

**Supported Rules and Applicability:**  
[reuse skill: sequential-prerequisite-validation | when: calibration required before assembly | provides: dependency enforcement]  

The trajectory demonstrates that the `assemble_unit` operation failed due to a **missing_processing_prerequisite**. Observations indicate that the `assemble_unit` step required an unmet input, which the evidence rules out being the `activated_joint`, `shape_joint`, `form_core`, or `treat_core` outputs (all present before the failure). This untested possibility points to the **calibrated fixture** (`output:calibrate_bench`) as the missing prerequisite, inferred from the failure to proceed after completing three other steps.  

**Unresolved Cases:**  
- The exact dependency chain for `assemble_unit` is not explicitly defined in the tool descriptions, leaving alternative prerequisites (e.g., `tune_unit` or `package_unit`) as unresolved possibilities.  
- The failure could also stem from resource constraints (e.g., insufficient work units), though the trajectory shows 20 work units remaining post-failure, ruling out immediate resource exhaustion.  

**Actionable Guidance:**  
To avoid failure, ensure `calibrate_bench` is executed **before** `assemble_unit` in future workflows. This aligns with the observed pattern that calibration (a common preassembly step) may be a hidden prerequisite. Independent operations like `form_core`, `shape_joint`, and `treat_core` can proceed in parallel but must precede `assemble_unit` only if `calibrate_bench` is completed.  

**Caveats:**  
This skill is provisional and applies only to the observed case. It does not establish a universal rule, as other workflows may have different dependencies. Always verify prerequisites via `inspect` before critical steps.
