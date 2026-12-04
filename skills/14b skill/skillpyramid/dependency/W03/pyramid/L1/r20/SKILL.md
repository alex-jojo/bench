---
name: dependency-w03-r20
description: |
  Provisional Skill: Packaging Required for Delivery (with prerequisite validation)
---

### Provisional Skill: Packaging Required for Delivery

**Supported Rules**:  
- The `deliver` tool requires all outputs specified in the product's acceptance rule.  
- The trajectory shows that executing `assemble_unit` (step 6) did not trigger delivery acceptance, implying additional prerequisites (e.g., `package_unit`) were unmet.  

**Applicability**:  
- Packaging (`package_unit`) must be completed before delivery. The failure at step 7 (`deliver`) occurred despite completing `assemble_unit`, suggesting the acceptance rule includes `output:package_unit` as a required input.  

**Unresolved Cases**:  
- The exact acceptance rule for delivery is not explicitly stated in the provided context. While the evidence rules out delivering without packaging, alternative explanations (e.g., missing `calibrate_bench` or `tune_unit` outputs) remain untested due to limited observations.  

**Observations**:  
- All steps up to `assemble_unit` were processed successfully but did not satisfy delivery conditions.  
- No call to `package_unit` was made, leaving its output unproduced.  

**Workflow**:  
1. [reuse skill: prerequisite-validation-for-processing-steps | when: verifying delivery prerequisites | provides: confirmed dependencies]  
2. Confirm `package_unit` output is available in available_outputs before invoking `deliver`  
3. If `package_unit` is unmet, execute `package_unit` first to satisfy delivery requirements  

**Verification**:  
Check that `package_unit` output is present in available_outputs before attempting delivery, with validation confirmed via prerequisite-validation-for-processing-steps  

**Constraints / Guardrails**:  
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece  
- Delivery requires explicit validation of `package_unit` output via prerequisite-validation-for-processing-steps  
- Order matters: packaging must precede delivery  

**Output**:  
Validation confirmation that `package_unit` output is available for delivery, with prerequisite checks delegated to shared validation logic
