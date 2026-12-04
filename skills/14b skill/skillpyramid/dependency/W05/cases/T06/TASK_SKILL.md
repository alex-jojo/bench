# Product Delivery Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery workflow requiring validation of prerequisites and sequential processing of remaining steps to meet delivery acceptance rules.

## Possible Strategies
Leverage pre-existing core and joint outputs, perform required packaging steps, validate prerequisites through inspection, then submit via delivery tool.

## Retrieved Lessons
- **dependency-w05-r10**: Confirms delivery requires sequential processing of core operations with prerequisite validation, including calibration, tuning, and packaging.
- **dependency-w05-r08**: Demonstrates that delivering requires completing `package_unit` after sequential processing steps and validating all outputs.
- **dependency-w05-r19**: Highlights the need to validate prerequisites before executing assembly-related operations.

## Execution Checklist
1. **Verify starting_stock** contains: `output:treat_core`, `output:form_core`, `output:activate_joint`, `output:assemble_unit`, `output:shape_joint` (confirmed in initial observation).
2. **Execute missing processing**:
   - Run `package_unit` to produce `output:package_unit` (required for delivery acceptance).
3. **Validate prerequisites**:
   - Use `inspect` to confirm all required outputs (`output:package_unit` and existing stock) are present in `available_outputs`.
4. **Submit via delivery tool**:
   - Use `deliver` only after inspection confirms all delivery prerequisites are satisfied.

## Cautions
- Must not reprocess already-present outputs (e.g., `treat_core`, `form_core`, `assemble_unit`).
- Must verify all delivery prerequisites through inspection before submission.
- Must use exactly 1 delivery submission attempt.
- Must account for work_units consumption during processing (24 available, 1 unit required for `package_unit`).

Current observations and environment feedback always override this skill.