# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing to assemble, tune, and deliver a product using pre-existing core/joint outputs, ensuring all required outputs are generated before submission.

## Possible Strategies
1. Confirm all required inputs are available from starting stock
2. Assemble unit using core and joint components
3. Tune the assembled unit
4. Submit for delivery

## Retrieved Lessons
- **Direct Tool Application:** Use `assemble_unit` and `tune_unit` directly when inputs are available (from `direct-tool-application`).
- **Prerequisite Validation:** Ensure `assemble_unit` requires `form_core` and `shape_joint` (already present in starting_stock).
- **Submission Rule:** Use `deliver` when all required outputs (from `assemble_unit`, `tune_unit`, `form_core`, `treat_core`) are available.

## Execution Checklist
1. **Verify Inputs:** Confirm `form_core` (from starting_stock) and `shape_joint` (from starting_stock) are available  
2. **Execute Assemble Unit:** Run `assemble_unit` to produce `output:assemble_unit`  
3. **Execute Tune Unit:** Run `tune_unit` to produce `output:tune_unit`  
4. **Inspect Outputs:** Use `inspect` to confirm `output:assemble_unit` and `output:tune_unit` are in `available_outputs`  
5. **Submit for Delivery:** Execute `deliver` when all required outputs (including pre-existing `form_core`, `treat_core`) are present  

## Cautions
- **Work Unit Limits:** Monitor remaining work units (24 available) - `assemble_unit` and `tune_unit` each cost 1 work unit  
- **Call Limits:** 32 calls available - avoid redundant processing  
- **Prerequisite Order:** `assemble_unit` must complete before `tune_unit`  
- **Submission Tool:** Use `deliver` exclusively for final submission - `finish_work_order` is for local orders only  
- **No Packaging Needed:** This workflow does not require `package_unit` as it's not listed in the product acceptance rule  

Current observations and environment feedback always override this skill.