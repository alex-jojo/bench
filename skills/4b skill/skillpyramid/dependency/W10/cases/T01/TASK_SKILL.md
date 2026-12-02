# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of tool-based processing to produce a qualified product-vela through core formation, joint shaping, and final assembly stages.

## Possible Strategies
Follow the workflow: form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → package_unit. Ensure all required outputs are generated in order and submit via finish_work_order.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Structured workflow sequencing for core preparation, forming, assembly, joint shaping, calibration, tuning, and packaging.
- **dependency-w10-r09**: Required output tracking and validated sequence of form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver.
- **dependency-w10-r06**: Targeted product processing with assemble_unit, shape_joint, and calibrate_bench as critical steps.

## Execution Checklist
1. **Check starting_stock**: Confirm availability of required pre-supplied outputs (e.g., activate_joint, treat_core). If not present, process treat_core first.
2. **form_core**: Run the core-forming station to produce formed core output (requires treat_core from starting_stock).
3. **treat_core**: Process the core-treatment station to generate treated core output (if not in starting_stock).
4. **shape_joint**: Run the joint-shaping station to produce shaped joint output (requires activate_joint from starting_stock).
5. **activate_joint**: Run the joint-activation station to produce activated joint output (if not in starting_stock).
6. **assemble_unit**: Execute the assembly station to create assembly-station output.
7. **tune_unit**: Run the tuning station to achieve tuning-station output.
8. **package_unit**: Run the packaging station to generate packaging-station output.
9. **finish_work_order**: Submit the fully assembled product-vela when all required outputs are present in available_outputs.

## Cautions
- Ensure all prerequisite outputs are available before proceeding. If missing, process them first to avoid resource exhaustion.
- Monitor work_units to avoid exceeding limits during processing.
- Do not skip steps in the sequence, as each step depends on the previous one.
- If starting_stock lacks required outputs, process them directly before proceeding.
- Verify that all required outputs (e.g., assemble_unit, shape_joint, package_unit) are present in available_outputs before submission.