

```markdown
# Skill: W11 Work Order Processing Guide

## Application Procedure
1. **Check Starting Stock**: Verify if the target output is already present in `starting_stock`. If so, submit directly using `finish_work_order` (R01, R20).
2. **Process Required Steps**: If the target requires processing, follow the sequence below, ensuring all prerequisites are met:
   - **Core Preparation**: 
     - If `treat_core` is missing, run `treat_core` (R01). 
     - If `form_core` is required, run `form_core` (R02, R11). 
   - **Joint Activation**: 
     - If `activate_joint` is missing, run `activate_joint` (R03). 
     - If `shape_joint` is required, run `shape_joint` (R04, R12). 
   - **Assembly & Calibration**: 
     - Run `assemble_unit` (R05, R09) after `form_core` and `activate_joint`. 
     - Run `calibrate_bench` (R06, R14) after `shape_joint`. 
   - **Tuning & Packaging**: 
     - Run `tune_unit` (R07, R15) after `assemble_unit` and `shape_joint`. 
     - Run `package_unit` (R16, R17) after `tune_unit`. 
3. **Submission**: 
   - For **local orders**: Use `finish_work_order` (R03, R07). 
   - For **product/delivery orders**: Use `deliver` (R08, R19) only after all acceptance rule outputs are available. 
   - Always inspect `available_outputs` (R05, R19) before submission to confirm completeness.

## Conditional Rules
- **Direct Submission**: 
  - If `output:treat_core` or `output:form_core` is in `starting_stock`, skip processing (R01, R02). 
  - If `output:assemble_unit` is in `starting_stock` and no dependencies are missing, submit directly (R05). 
- **Prerequisite Checks**: 
  - `shape_joint` requires `activate_joint` (R12). 
  - `form_core` requires `treat_core` (R11). 
  - `assemble_unit` requires `form_core` and `activate_joint` (R13). 
  - `calibrate_bench` requires `shape_joint` (R06). 
  - `tune_unit` requires `assemble_unit` and `shape_joint` (R15). 
  - `package_unit` requires `tune_unit` (R17). 
- **Submission Validity**: 
  - `finish_work_order` is valid for local orders (R03). 
  - `deliver` is valid for product orders only if all acceptance rule outputs are present (R19). 
  - Repeating steps (e.g., re-running `treat_core`) invalidates the workpiece (R20). 

## Unresolved Cases
- **Dependency Conflicts**: 
  - `form_core` may or may not require `treat_core` depending on context (R11 vs. R02). 
  - `calibrate_bench` may require additional steps beyond `shape_joint` (R14). 
- **Order Flexibility**: 
  - The sequence `calibrate_bench` → `tune_unit` is valid, but other orders may require different sequences (R08). 
- **Missing Prerequisites**: 
  - `package_unit` failure may stem from missing `tune_unit` or unobserved dependencies (R16, R19). 
- **Tool Redundancy**: 
  - `form_core` may be redundant if `treat_core` is already present (R02). 
  - `inspect` is not explicitly required for submission, but its absence may invalidate delivery (R19). 

## Reservations
- This guide is based on observed trajectories and cannot generalize to all configurations. 
- Conflicts between rules (e.g., `form_core` vs. `treat_core` dependencies) require contextual validation. 
- Missing steps (e.g., `package_unit`) directly invalidate submission (R19). 
- Repeating steps (e.g., re-running `treat_core`) permanently scraps the workpiece (R20). 

## Key Constraints
- **Single-Use Processing**: Completed operations cannot be reused (R05). 
- **Resource Limits**: Work units are consumed per action; optimize step order to avoid exhaustion. 
- **Terminal Validation**: Always inspect `available_outputs` before submission to confirm all required outputs are present. 
```