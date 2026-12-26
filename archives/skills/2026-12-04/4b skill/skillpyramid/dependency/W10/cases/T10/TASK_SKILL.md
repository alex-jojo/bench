# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product through sequential tool-based processing, leveraging pre-supplied treated core and completing all required outputs for delivery.

## Possible Strategies
1. **Activate Joint**: Run `activate_joint` to prepare the joint for shaping (required for `shape_joint`).  
2. **Form Core**: Use `form_core` with the pre-supplied `treated_core` to generate the formed core.  
3. **Shape Joint**: Apply `shape_joint` after activating the joint.  
4. **Assemble Unit**: Execute `assemble_unit` using the formed core and shaped joint.  
5. **Calibrate Bench**: Perform `calibrate_bench` to ensure fixture alignment.  
6. **Tune Unit**: Run `tune_unit` to finalize unit adjustments.  
7. **Package Unit**: Use `package_unit` to prepare the product for delivery.  
8. **Deliver**: Submit the fully assembled product via `deliver` when all outputs are validated.  

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Structured sequence of core formation, joint shaping, assembly, and packaging.  
- **dependency-w10-r09**: Core-delivery dependencies require `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver`.  
- **dependency-w10-r08**: Assembly requires `treat_core` (pre-supplied) and `form_core`, with `deliver` validated after all steps.  

## Execution Checklist
1. **Check Prerequisites**:  
   - `treated_core` is available (starting stock).  
   - `activate_joint` must be run first (not in starting stock).  
2. **Run `activate_joint`**:  
   - Required to enable `shape_joint`.  
3. **Run `form_core`**:  
   - Uses `treated_core` (starting stock) to produce `output:form_core`.  
4. **Run `shape_joint`**:  
   - Requires `activate_joint` output.  
5. **Run `assemble_unit`**:  
   - Uses `form_core` and `shape_joint` outputs.  
6. **Run `calibrate_bench`**:  
   - Ensures fixture alignment for subsequent steps.  
7. **Run `tune_unit`**:  
   - Finalizes unit adjustments.  
8. **Run `package_unit`**:  
   - Packages the assembled product.  
9. **Submit via `deliver`**:  
   - Valid only after all outputs (`output:package_unit`, `output:assemble_unit`, etc.) are present.  

## Cautions
- **Resource Management**: Monitor work units (each processing step costs 1).  
- **Order Dependency**: `activate_joint` must precede `shape_joint`.  
- **No Skipping Steps**: All steps in the sequence are required for product qualification.  
- **Starting Stock Limitation**: `activate_joint` is not in starting stock, so it must be explicitly run.  
- **Final Validation**: Use `inspect` to confirm all outputs are available before submitting.  

Current observations and environment feedback always override this skill.