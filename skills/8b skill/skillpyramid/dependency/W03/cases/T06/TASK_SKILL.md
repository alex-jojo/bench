# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging preexisting calibrated fixture, treated core, and tuning-station outputs to minimize processing steps while meeting acceptance rules.

## Possible Strategies
1. **Direct Tuning**: Use the preexisting calibrated fixture and tuning-station output to generate `output:tune_unit` directly via `tune_unit` (as per dependency-w03-r07).  
2. **Assembly**: Confirm `output:assemble_unit` requires `output:activate_joint` and `output:shape_joint` (from dependency-w03-r10), but these are not in starting stock. Instead, use available `treated_core` and `tuning_unit` to bypass these steps.  
3. **Submission**: Finalize via `deliver` once all required outputs are confirmed (no packaging needed per task instruction).

## Retrieved Lessons
- **dependency-w03-r07**: Directly use `tune_unit` with preexisting `calibrate_bench` and `tune_unit` outputs.  
- **dependency-w03-r10**: Prioritize `activate_joint` → `shape_joint` → `assemble_unit` sequence if inputs are missing, but skip if preexisting outputs suffice.  
- **dependency-w03-r17**: Avoid `package_unit` unless explicitly required (not in this task).  

## Execution Checklist
- **Confirm Starting Stock**:  
  - `output:calibrate_bench` (preexisting)  
  - `output:treat_core` (preexisting)  
  - `output:tune_unit` (preexisting)  
- **Process Steps**:  
  1. `tune_unit` (uses `calibrate_bench` and `tune_unit` directly)  
  2. `assemble_unit` (assumes `treated_core` and `tune_unit` fulfill prerequisites)  
- **Verify Completion**:  
  - Use `inspect` to confirm `output:assemble_unit` and `output:tune_unit` in `available_outputs`  
- **Submit**:  
  - Use `deliver` once all required outputs are confirmed  

## Cautions
- **Prerequisite Risks**: If `assemble_unit` fails, verify if `activate_joint`/`shape_joint` are required (not in starting stock).  
- **Work Units**: Monitor remaining calls (24 units) to avoid overuse.  
- **Submission Validity**: Ensure `deliver` is used only after all acceptance rules are met (no explicit packaging needed here).  

Current observations and environment feedback always override this skill.