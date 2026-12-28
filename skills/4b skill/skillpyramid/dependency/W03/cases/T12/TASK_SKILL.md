# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially processing pre-supplied core and joint components, ensuring all required outputs are validated before submission.

## Possible Strategies
1. **Prerequisite Validation**: Confirm all starting stock outputs (formed core, treated core, activated joint, calibrated fixture) are available.
2. **Sequential Processing**: Execute required steps in order: shape_joint → assemble_unit → tune_unit → package_unit.
3. **Final Submission**: Validate all outputs and submit via `finish_work_order`.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Ensure all starting stock outputs are validated before processing.
- **sequential-assembly-validation-workflow**: Follow the required sequence of processing steps to meet acceptance criteria.

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `form_core` and `treat_core` are present (starting stock).  
   - Confirm `activate_joint` is present (starting stock).  
   - Confirm `calibrate_bench` is present (starting stock).  

2. **Run Shape Joint**:  
   - Execute `shape_joint` using `activate_joint` as input.  
   - Verify output `shape_joint` is available.  

3. **Assemble Unit**:  
   - Execute `assemble_unit` using `shape_joint` and `form_core` as inputs.  
   - Verify output `assemble_unit` is available.  

4. **Tune Unit**:  
   - Execute `tune_unit` using `assemble_unit` as input.  
   - Verify output `tune_unit` is available.  

5. **Package Unit**:  
   - Execute `package_unit` using `tune_unit` as input.  
   - Verify output `package_unit` is available.  

6. **Submit for Acceptance**:  
   - Use `finish_work_order` to submit the completed product-luma.  

## Cautions
- **Prerequisite Checks**: Skip or reorder steps only if explicitly allowed by rules (e.g., independent operations).  
- **Work Unit Usage**: Monitor remaining work units (start with 24). Each processing step consumes 1 work unit.  
- **Final Validation**: Ensure all required outputs (`package_unit`, `assemble_unit`, etc.) are present before submission.  
- **Failure Handling**: If any step fails, the workpiece is scrapped. Reattempt only if missing prerequisites are resolved.  

Current observations and environment feedback always override this skill.