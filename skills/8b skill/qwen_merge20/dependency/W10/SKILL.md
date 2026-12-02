

# Standalone Skill: W10 Work Order Execution Guide

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify starting_stock and available_outputs. Confirm all prerequisites for the target output.
2. **Process Required Steps**: Execute tools in dependency order, reusing available outputs. For example:
   - If target is `output:treat_core`, apply `treat_core` directly (R01).
   - If target is `form_core`, ensure `calibrate_bench` is completed first (R11).
   - If target is `assemble_unit`, confirm `form_core` and `treat_core` are available (R13).
3. **Finalize Submission**: 
   - For local orders (e.g., `output:form_core`), use `finish_work_order` after producing the target.
   - For product/delivery orders, ensure all acceptance rule outputs are completed (e.g., `package_unit` for delivery, R20), then use `deliver`.

## Conditional Rules
- **Direct Treated Core Production**:  
  If target is `output:treat_core` and `starting_stock` includes it, apply `treat_core` directly (R01).  
  *Exception*: If `form_core` or `calibrate_bench` is required by the acceptance rule, this step is invalid.

- **Core Formation with Calibration**:  
  To produce `output:form_core`, `calibrate_bench` must be completed first (R11).  
  *Exception*: If `form_core` is explicitly required as a standalone output (e.g., local order), skip calibration (R02).

- **Joint Activation and Shaping**:  
  - `activate_joint` can be applied directly if `starting_stock` includes it (R03).  
  - `shape_joint` requires `output:activate_joint` (R04).  
  *Exception*: If `shape_joint` is part of a product order, ensure `assemble_unit` and `calibrate_bench` are completed (R06).

- **Assembly and Tuning Dependencies**:  
  - `assemble_unit` requires `form_core`, `shape_joint`, and `treat_core` (R13).  
  - `tune_unit` requires `calibrate_bench` (R16).  
  *Exception*: If `assemble_unit` is a standalone local order, skip `form_core` (R05).

- **Product Delivery Workflow**:  
  For delivery orders, ensure all outputs in the acceptance rule are completed (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`, R20).  
  *Exception*: If the target is a single output (e.g., `output:form_core`), use `finish_work_order` instead of `deliver`.

- **Single-Use Constraint**:  
  Repeating a completed tool (e.g., `form_core`) scraps the workpiece. Always verify prerequisites before processing (R02, R11).

## Unresolved Cases
- **Calibration Necessity**:  
  - Is `calibrate_bench` always required for `form_core` (R11) or can it be skipped in some contexts (R02)?  
  - Does `calibrate_bench` depend on `assemble_unit` (R15) or other outputs?

- **Package Unit Prerequisites**:  
  - What inputs are required for `package_unit` (R17)? The trajectory failed due to missing prerequisites, but the exact dependency is unspecified.

- **Order Reordering**:  
  - Can `tune_unit` precede `calibrate_bench` if dependencies are met (R06)? The evidence does not clarify this.

- **Treat Core vs. Form Core**:  
  - Is `treat_core` a prerequisite for `form_core` (R13) or independent (R02)? The trajectory confirms `form_core` can succeed without `treat_core` in some cases.

- **Submission Tool Selection**:  
  - When is `deliver` vs. `finish_work_order` appropriate? The distinction depends on whether the target is a local order or product/delivery rule (R02, R20).