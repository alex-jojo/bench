# Product-Luma Assembly Workflow with Direct Tool Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using sequential tool execution with available resources and starting stock.

## Possible Strategies
Use direct tool execution on the treated core (already present) and required components in optimal order to produce product-luma. Prioritize steps that generate missing outputs for assembly.

## Retrieved Lessons
- **product-luma-assembly**: Direct tool execution for core steps (activate_joint, shape_joint, assemble_unit) and submission via finish_work_order.
- **sequential-processing-product-luma**: Tool execution sequence for assembly (shape_joint, treat_core, form_core, assemble_unit) but adjusted to use only required steps.
- **dependency-w03-r19**: Core formation and treatment with direct tool execution, but adapted to use only necessary steps.

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (required for assembly).
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (required for assembly).
3. **Assemble Unit**: Run `assemble_unit` using `output:activate_joint`, `output:shape_joint`, and `treat_core` (already available) to produce `output:assemble_unit`.
4. **Submit Product**: Run `finish_work_order` to submit the completed product-luma.

## Cautions
- Ensure `output:activate_joint` and `output:shape_joint` are available before assembling.
- Do not reprocess `treat_core` as it is already in starting stock.
- Verify all required outputs are available via inspection before submission.
- Missing prerequisites (e.g., calibration) may cause failure but are not required in this workflow.