# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps in optimal order, leveraging existing treated core from starting_stock, and ensuring all delivery acceptance rule outputs are met.

## Possible Strategies
1. **Confirm Treated Core Availability**: Verify `output:treat_core` is present in starting_stock (already confirmed).
2. **Execute Required Processing**:
   - Process `form_core` to generate formed core (required for `assemble_unit`).
   - Process `activate_joint` to generate activated joint (required for `shape_joint` and `assemble_unit`).
   - Process `shape_joint` to produce shaped joint (required for `assemble_unit`).
   - Process `calibrate_bench` to generate calibrated fixture (required for `tune_unit`).
   - Execute `assemble_unit` using formed core, activated joint, and treated core.
   - Run `tune_unit` with calibrated fixture to refine assembly.
   - Finalize with `package_unit` to prepare for delivery.
3. **Verify All Outputs**: Confirm all required outputs for delivery acceptance are available.
4. **Submit for Delivery**: Use `deliver` to finalize the product.

## Retrieved Lessons
- **Direct Processing with Prerequisite**: Use `treat_core` directly from starting_stock (no processing needed).  
- **Sequential Processing**: Follow `form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit` to meet dependencies.  
- **Delivery Completeness**: Ensure `package_unit` is executed to avoid rejection (as seen in dependency-w11-r19).  

## Execution Checklist
1. **Check Treated Core**: Confirm `output:treat_core` is in starting_stock (already present).  
2. **Run `form_core`**: Produce `output:form_core` (costs 1 work unit).  
3. **Run `activate_joint`**: Produce `output:activate_joint` (costs 1 work unit).  
4. **Run `shape_joint`**: Produce `output:shape_joint` (costs 1 work unit).  
5. **Run `calibrate_bench`**: Produce `output:calibrate_bench` (costs 1 work unit).  
6. **Run `assemble_unit`**: Use `form_core`, `activate_joint`, and `treat_core` (costs 1 work unit).  
7. **Run `tune_unit`**: Use `calibrate_bench` output (costs 1 work unit).  
8. **Run `package_unit`**: Finalize product (costs 1 work unit).  
9. **Inspect Outputs**: Verify all required outputs are available in `available_outputs`.  
10. **Deliver**: Submit via `deliver` (costs 0 work units).  

## Cautions
- **Missing Steps**: Omitting `package_unit` will cause delivery failure (as seen in dependency-w11-r19).  
- **Resource Limits**: 24 work units are available; ensure steps do not exceed this.  
- **Prerequisite Checks**: Confirm all inputs for each tool are available before execution.  
- **No Redundant Processing**: Avoid reprocessing existing outputs (e.g., `treat_core` is already present).  

Current observations and environment feedback always override this skill.