# Product Delivery Workflow with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a validated sequence of processing steps to produce and deliver a qualified product, ensuring all prerequisites are met through inspection before tool execution.

## Possible Strategies
1. Validate starting stock components (treated_core, formed_core) via inspection
2. Execute shape_joint after confirming form_core and treat_core availability
3. Activate joint using shaped joint output
4. Assemble unit with core components and shaped joint
5. Calibrate bench before tuning unit
6. Tune unit for quality assurance
7. Package final product
8. Submit for delivery acceptance

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm availability of `form_core`, `treat_core`, and other required outputs before executing dependent tools (from dependency-w09-r12)
- **Sequential Execution**: Follow the validated order of `shape_joint` → `activate_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` (from dependency-w09-r10)
- **Tool-Specific Requirements**: Ensure `assemble_unit` requires both `form_core` and `shape_joint` (from dependency-w09-r05)
- **Final Validation**: Confirm all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available before delivery (from dependency-w09-r09)

## Execution Checklist
1. **Inspect** workpiece to confirm `treat_core` and `form_core` are available in starting stock
2. **Execute shape_joint** if prerequisites (form_core, treat_core) are confirmed via inspection
3. **Inspect** to verify `shape_joint` output is available
4. **Execute activate_joint** using shaped joint output
5. **Inspect** to confirm `activate_joint` completion
6. **Execute assemble_unit** with form_core and shape_joint as inputs
7. **Inspect** to validate `assemble_unit` output
8. **Execute calibrate_bench** before tuning unit
9. **Inspect** to confirm calibrated fixture availability
10. **Execute tune_unit** after calibration
11. **Inspect** to verify tuning-station output
12. **Execute package_unit** to finalize product
13. **Inspect** to ensure packaging-station output is available
14. **Deliver** product using `deliver` tool when all outputs are confirmed

## Cautions
- **Prerequisite Enforcement**: Skip tool execution if inspection reveals missing prerequisites to avoid `missing_processing_prerequisite` errors
- **Work Unit Management**: Monitor remaining work units (24 available) to avoid exceeding limits during multiple tool executions
- **Call Limit Awareness**: Track remaining calls (32 available) to ensure all steps complete before call quota is reached
- **Final Validation**: Always inspect after each tool execution to confirm outputs are available before proceeding to next step
- **Submission Requirement**: Only use `deliver` when all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are confirmed in `available_outputs`

Current observations and environment feedback always override this skill.