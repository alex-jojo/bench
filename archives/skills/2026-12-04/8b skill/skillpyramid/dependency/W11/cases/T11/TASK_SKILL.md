# Product Delivery Workflow with Pre-Existing Cores

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-existing treated_core and formed_core from starting_stock, following optimal processing order to minimize calls and avoid redundant operations.

## Possible Strategies
1. Leverage existing treated_core and formed_core from starting_stock
2. Execute required processing in sequence: shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit → deliver
3. Avoid reprocessing pre-existing outputs (treated_core/form_core)
4. Verify all required outputs are completed before submission

## Retrieved Lessons
- **Avoid redundant processing** (dependency-w11-r20): Do not reprocess already available treated_core/form_core
- **Sequential dependency chain** (dependency-w11-r08): shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
- **Assembly prerequisites** (dependency-w11-r13): assemble_unit requires form_core, treat_core, shape_joint, and calibrate_bench
- **Direct production** (dependency-w11-r01): Use existing cores without additional treatment steps

## Execution Checklist
- [ ] Confirm treated_core and formed_core are present in starting_stock
- [ ] Run shape_joint to produce shaped_joint (requires no inputs)
- [ ] Run calibrate_bench to produce calibrated_fixture (requires no inputs)
- [ ] Run assemble_unit requiring: 
  - form_core (already present)
  - treat_core (already present)
  - shaped_joint (from shape_joint)
  - calibrated_fixture (from calibrate_bench)
- [ ] Run tune_unit to produce tuning_station output (requires no inputs)
- [ ] Run package_unit to produce packaging_station output (requires no inputs)
- [ ] Use deliver tool to submit final product (requires all intermediate outputs and pre-existing cores)

## Cautions
- Do not reprocess treated_core/form_core as they are already present
- Ensure all required outputs are completed before submission
- Monitor remaining work units (24 available) and calls (32 remaining)
- Verify outputs with inspect tool if processing order uncertainty persists
- Avoid executing tools whose outputs are already available in starting_stock

Current observations and environment feedback always override this skill.