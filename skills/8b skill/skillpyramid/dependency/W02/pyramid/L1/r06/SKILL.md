---
name: dependency-w02-r06
description: |
  Skill: Direct Calibration Output Production with Prerequisite Validation
---

### Skill: Direct Calibration Output Production with Prerequisite Validation  
**Supported Rules**:  
1. **Prerequisite Validation**: Use [reuse skill: sequential-prerequisite-validation | when: calibration workflow starts | provides: sequential dependency checks] to validate all required prerequisites before calibration.  
2. **Calibration Tool Application**: If the target is `output:calibrate_bench` and prerequisites are validated, directly use the `calibrate_bench` tool to produce the required output. This bypasses intermediate steps for single-output calibration tasks.  
3. **Inspection Verification**: Always inspect after critical operations (e.g., calibration) to confirm outputs are available before submission. This ensures alignment with the work order's acceptance rules.  
4. **Submission Tool Selection**: For local orders requiring a single output (e.g., `output:calibrate_bench`), use `finish_work_order` for submission.  

**Applicability**:  
- Valid for work orders with a target of `output:calibrate_bench` and no intermediate processing dependencies, after prerequisite validation.  
- Requires the `calibrate_bench` tool to be available and the starting stock to lack the required output.  

**Unresolved Cases**:  
- **Multiple Output Dependencies**: If the target requires multiple outputs (e.g., a product order), this rule does not apply. Further steps (e.g., assembly, packaging) may be necessary.  
- **Failed Inspection**: If inspection after calibration fails (e.g., due to resource constraints or tool errors), this trajectory’s steps would not apply.  
- **Alternative Submission Tools**: For product/delivery orders, `deliver` might be required instead of `finish_work_order`, depending on the acceptance rule.  

**Evidence-Ruled Out**:  
- Repeating `calibrate_bench` after success is invalid (scraps the workpiece).  
- Using `inspect` without prior processing has no effect (no outputs available).  

**Untested Possibilities**:  
- Whether `calibrate_bench` can be part of a larger workflow (e.g., as an intermediate step for another tool).  
- Whether resource constraints (e.g., work units) could delay or prevent calibration in other scenarios.  

This skill is specific to the observed case but now delegates prerequisite validation to the higher-level `sequential-prerequisite-validation` skill.
