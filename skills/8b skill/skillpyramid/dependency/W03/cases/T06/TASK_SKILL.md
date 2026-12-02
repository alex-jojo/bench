# Product-Luma Assembly Workflow with Direct Tool Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using pre-existing treated core, calibrated fixture, and tuning-station outputs from starting_stock, then deliver it through sequential tool execution.

## Possible Strategies
1. Leverage pre-existing outputs: `treat_core`, `calibrate_bench`, and `tune_unit` from starting_stock
2. Execute required processing in optimal sequence: activate_joint → shape_joint → assemble_unit
3. Verify outputs through inspection before submission
4. Submit final product using the designated delivery tool

## Retrieved Lessons
- **Core Preparation**: Treated core (`treat_core`) and calibrated fixture (`calibrate_bench`) are already available, eliminating the need to reprocess `form_core` or `calibrate_bench`
- **Joint Activation & Shaping**: `activate_joint` and `shape_joint` must be executed sequentially to produce required joint outputs
- **Assembly Dependency**: `assemble_unit` requires outputs from `shape_joint` and `activate_joint` (already in starting_stock)
- **Submission**: Use `deliver` tool for final submission as specified in task parameters

## Execution Checklist
1. **Confirm Starting Materials**:
   - Verify `treat_core` (from starting_stock)
   - Confirm `calibrate_bench` (from starting_stock)
   - Check `tune_unit` (from starting_stock) is available

2. **Execute Joint Processing**:
   - Run `activate_joint` to produce `output:activate_joint`
   - Run `shape_joint` to produce `output:shape_joint`

3. **Assemble Unit**:
   - Run `assemble_unit` to produce `output:assemble_unit`
   - This requires `output:activate_joint` and `output:shape_joint` as inputs

4. **Final Verification**:
   - Use `inspect` to confirm `output:assemble_unit` is available
   - Check remaining work units (minimum 21 units remain after 3 processing steps)

5. **Submit for Delivery**:
   - Run `deliver` to submit the completed product
   - This requires all outputs in the product's acceptance rule to be available

## Cautions
- **No Repeats**: Do not reprocess `treat_core` or `calibrate_bench` as they are already in starting_stock
- **Work Unit Management**: 3 processing steps will consume 3 work units (24 available)
- **Submission Tool**: Use `deliver` instead of `finish_work_order` as specified in task parameters
- **Order Sensitivity**: `activate_joint` must precede `shape_joint` which must precede `assemble_unit`

Current observations and environment feedback always override this skill.