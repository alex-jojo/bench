# Product-Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion by leveraging pre-existing starting stock outputs and executing missing processing steps in optimal order.

## Possible Strategies
1. Verify pre-existing outputs from starting stock
2. Execute missing processing steps in optimal order
3. Submit the completed product-orion through the designated submission tool

## Retrieved Lessons
- **Avoid redundant processing** (dependency-w11-r20): Do not reprocess outputs already present in starting stock (e.g., `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`).
- **Required outputs** (dependency-w11-r07): Ensure `shape_joint`, `calibrate_bench`, and `tune_unit` are completed, along with `activate_joint` from starting stock.
- **Submission** (dependency-w11-r06): Use `finish_work_order` once all required outputs are available.

## Execution Checklist
1. **Confirm pre-existing outputs**: 
   - `output:form_core` (formed core) is present
   - `output:shape_joint` (shaped joint) is present
   - `output:calibrate_bench` (calibrated fixture) is present
   - `output:activate_joint` (activated joint) is present
   - `output:treat_core` (treated core) is present
   - `output:assemble_unit` (assembly-station output) is present

2. **Execute missing processing**:
   - Run `tune_unit` to produce `output:tune_unit` (requires 1 work unit, 1 call)

3. **Submit completed product**:
   - Use `finish_work_order` to submit `product-orion` (costs 0 work units, 0 calls)

## Cautions
- **Do not reprocess** pre-existing outputs (e.g., `form_core`, `treat_core`) as this will permanently scrap the workpiece.
- **Verify all required outputs** (`shape_joint`, `calibrate_bench`, `tune_unit`, `activate_joint`) are available before submission.
- **Monitor work units** (24 available) and remaining calls (32) to avoid resource exhaustion.

Current observations and environment feedback always override this skill.