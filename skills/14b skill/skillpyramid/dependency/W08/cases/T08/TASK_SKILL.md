# Product-Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-nova through sequential processing steps with interdependent requirements, leveraging pre-existing treated core output.

## Possible Strategies
1. Confirm starting_stock contains `output:treat_core` via inspection
2. Execute missing steps in optimal order: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit`
3. Verify all required outputs are available
4. Submit via `finish_work_order` when acceptance criteria are met

## Retrieved Lessons
- From *product-assembly-delivery-workflow*: Sequential processing requires strict dependency ordering (e.g., calibration must follow assembly)
- From *dependency-w08-r07*: Reusing pre-existing `output:treat_core` avoids redundant processing
- From *dependency-w08-r18*: Missing final output (likely `output:tune_unit`) caused prior submission failure

## Execution Checklist
1. [Inspect] Confirm `output:treat_core` is present in available_outputs
2. [Process] Execute `shape_joint` (consumes 1 work unit)
3. [Process] Execute `assemble_unit` (consumes 1 work unit)
4. [Process] Execute `calibrate_bench` (consumes 1 work unit)
5. [Process] Execute `tune_unit` (consumes 1 work unit)
6. [Inspect] Verify all required outputs (`output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`) are available
7. [Submit] Use `finish_work_order` to complete the work order

## Cautions
- Repeating any completed operation (e.g., `treat_core`) will permanently scrap the workpiece
- `tune_unit` must be executed after `calibrate_bench` to satisfy acceptance rules
- Verify all required outputs are present before submission to avoid rejection
- Work units are consumed per operation; prioritize steps that directly contribute to final qualification

Current observations and environment feedback always override this skill.