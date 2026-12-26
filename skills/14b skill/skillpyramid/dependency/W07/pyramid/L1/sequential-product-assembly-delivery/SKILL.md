---
name: sequential-product-assembly-delivery
description: |
  High-level abstract pattern for sequential processing chain in product assembly and delivery
---

# Sequential Product Assembly and Delivery Workflow  

## Purpose  
Define the compositional structure of a product assembly process requiring sequential execution of core treatment, joint shaping, assembly, calibration, tuning, packaging, and delivery, with strict dependency ordering and final delivery verification.  

## When to Use  
When assembling a product requiring multiple interdependent processing steps followed by delivery acceptance, ensuring all prerequisites are completed in sequence.  

## Inputs / Expected Context  
- Starting stock with unprocessed core (output:form_core, output:treat_core) and unactivated joints (output:activate_joint)  
- Available tools: treat_core, form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, deliver  

## Workflow  
1. **Core Preparation**:  
   - Execute `treat_core` → `form_core` (core treatment and formation)  
2. **Joint Processing**:  
   - Execute `activate_joint` → `shape_joint` (joint activation and shaping)  
3. **Assembly**:  
   - Execute `assemble_unit` (requires completed core and shaped joints)  
4. **Calibration**:  
   - Execute `calibrate_bench` (fixture calibration after assembly)  
5. **Tuning**:  
   - Execute `tune_unit` (requires assembled unit)  
6. **Packaging**:  
   - Execute `package_unit` (requires tuned unit and calibrated fixture)  
7. **Delivery**:  
   - Execute `deliver` (requires all prior outputs: form_core, treat_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit)  

## Verification  
- Confirm all intermediate outputs are present in `available_outputs` before proceeding to subsequent steps.  
- Final delivery succeeds only when all required outputs are completed in sequence.  

## Constraints / Guardrails  
- Processing steps are single-use; re-attempts invalidate the workpiece.  
- Delivery requires all outputs in the acceptance rule (form_core, treat_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit).  
- Independent steps (e.g., calibrate_bench) must be ordered to avoid missing prerequisites for later steps.  

## Output  
A fully assembled product with all required processing outputs, ready for delivery acceptance.
