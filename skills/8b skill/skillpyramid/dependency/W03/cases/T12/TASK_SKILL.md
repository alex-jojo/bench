# Product-Luma Assembly Workflow with Direct Tool Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing required processing steps in sequence using pre-existing core and joint components.

## Possible Strategies
1. Execute missing processing steps in optimal order using available tools
2. Verify output availability after each operation
3. Submit final product via `finish_work_order` when all requirements are met

## Retrieved Lessons
- **Core Preparation**: Formed core (`form_core`) and treated core (`treat_core`) are already present in starting stock and do not require reprocessing.
- **Joint Activation & Shaping**: Activated joint (`activate_joint`) is present, but shaped joint (`shape_joint`) must be produced explicitly.
- **Assembly Requirement**: `assemble_unit` is required to produce the assembly-station output, which is critical for product-luma acceptance.
- **Submission**: Use `finish_work_order` to submit the final product as it aligns with the target "produce one qualified product-luma."

## Execution Checklist
1. **Confirm Pre-Existing Components**:
   - Verify `form_core`, `calibrate_bench`, `activate_joint`, and `treat_core` are available from starting stock.
   - Confirm `shape_joint` output is not yet available (as indicated by "All other listed processing has not been performed").

2. **Execute Missing Processing**:
   - Run `shape_joint` to produce `output:shape_joint` (required for assembly).
   - Run `assemble_unit` to produce `output:assemble_unit` (critical for product-luma acceptance).

3. **Verify Completion**:
   - Inspect `available_outputs` to confirm `output:shape_joint` and `output:assemble_unit` are available.
   - Ensure all required outputs for product-luma are present (no need to reprocess `form_core`/`treat_core`).

4. **Submit Final Product**:
   - Use `finish_work_order` to submit the completed product-luma for acceptance.

## Cautions
- **Avoid Redundancy**: Do not reprocess `form_core` or `treat_core` as they are already present in starting stock.
- **Order Dependency**: `shape_joint` must be completed before `assemble_unit` (as `assemble_unit` depends on shaped joint output).
- **Resource Management**: Use remaining work units efficiently (24 units available for 2 critical steps).
- **Submission Validity**: Only use `finish_work_order` when all required outputs (`output:shape_joint`, `output:assemble_unit`) are confirmed available.

Current observations and environment feedback always override this skill.