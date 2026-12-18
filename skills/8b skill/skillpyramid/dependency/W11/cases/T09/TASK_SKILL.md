# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping, assembly, tuning, packaging, and final delivery steps in sequence.

## Possible Strategies
1. Execute core formation (`form_core`) as the first step since it is a prerequisite for assembly.
2. Use pre-existing `activate_joint` from starting_stock to skip joint activation.
3. Shape the joint (`shape_joint`) before calibration to meet assembly dependencies.
4. Calibrate the bench (`calibrate_bench`) to enable tuning.
5. Assemble and tune the unit using required intermediate outputs.
6. Package the completed product before final delivery.

## Retrieved Lessons
- **Direct Processing with Prerequisite**: Use `form_core` directly since no prior processing has been performed (starting_stock is empty).
- **Sequential Processing**: Follow the order `form_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver` to satisfy all dependencies.
- **Pre-Existing Inputs**: Leverage `activate_joint` and `treat_core` from starting_stock to avoid redundant processing.

## Execution Checklist
1. **Form Core**:  
   - Check: No prior processing has been performed (starting_stock is empty).  
   - Action: `form_core` (produces `output:form_core`).  

2. **Assemble Unit**:  
   - Check: `output:form_core` is available.  
   - Action: `assemble_unit` (requires `form_core` and `activate_joint` from starting_stock).  

3. **Shape Joint**:  
   - Check: `activate_joint` is available in starting_stock.  
   - Action: `shape_joint` (produces `output:shape_joint`).  

4. **Calibrate Bench**:  
   - Check: `shape_joint` output is available.  
   - Action: `calibrate_bench` (produces `output:calibrate_bench`).  

5. **Tune Unit**:  
   - Check: `assemble_unit`, `shape_joint`, and `calibrate_bench` outputs are available.  
   - Action: `tune_unit` (requires all prior outputs).  

6. **Package Unit**:  
   - Check: `tune_unit` output is available.  
   - Action: `package_unit` (produces `output:package_unit`).  

7. **Deliver**:  
   - Check: All required outputs (`form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`, `activate_joint`, `treat_core`) are available.  
   - Action: `deliver` to submit the final product.  

## Cautions
- **Work Unit Limits**: Monitor remaining work units (initially 24) to avoid exceeding the limit (32 calls allowed).  
- **Prerequisite Dependencies**: Ensure all intermediate outputs are available before proceeding to subsequent steps.  
- **No Reprocessing**: Avoid repeating steps if outputs are already present in `available_outputs`.  
- **Submission Validation**: Confirm all required outputs are present before using `deliver` to prevent rejection.  

Current observations and environment feedback always override this skill.