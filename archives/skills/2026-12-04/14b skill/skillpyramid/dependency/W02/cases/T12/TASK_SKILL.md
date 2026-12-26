# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-luma requiring sequential processing steps with strict prerequisites, leveraging pre-supplied core components and fixtures while minimizing calls.

## Possible Strategies
Follow the sequential dependency chain: confirm starting_stock components via inspection, execute missing steps in required order (shape_joint → assemble_unit), verify all prerequisites are met, then submit via finish_work_order.

## Retrieved Lessons
- **product-assembly-sequential-workflow**: Strict prerequisite dependencies require shape_joint before assemble_unit, and all outputs must be verified before submission.
- **sequential-product-assembly-prerequisite-workflow**: Core preparation (form_core/treat_core) and fixture calibration (calibrate_bench) are prerequisites for assembly, but already present in starting_stock.
- **dependency-w02-r05**: Pre-supplied components (form_core, calibrate_bench, activate_joint, treat_core) reduce required processing steps but require verification via inspect.

## Execution Checklist
1. **Inspect** to confirm starting_stock contains: `output:form_core`, `output:calibrate_bench`, `output:activate_joint`, `output:treat_core`.
2. **Execute shape_joint** (missing in starting_stock) to produce `output:shape_joint`.
3. **Execute assemble_unit** (missing in starting_stock) to produce `output:assemble_unit`.
4. **Inspect** again to verify all required outputs for product-luma are present in available_outputs.
5. **Submit** using `finish_work_order` when all prerequisites are confirmed.

## Cautions
- Repeating completed operations (e.g., re-running calibrate_bench) will permanently scrap the workpiece.
- Ensure `output:assemble_unit` is completed before submission, as it is explicitly required for product-luma acceptance.
- Work unit limits (24 available) and remaining calls (32) must be monitored to avoid exhausting resources during processing.

Current observations and environment feedback always override this skill.