# Product Delivery Core Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver a qualified product by completing required assembly and calibration steps, leveraging pre-existing treated and formed core outputs.  

## Possible Strategies  
1. Reuse pre-existing `output:form_core` and `output:treat_core` from starting stock.  
2. Execute missing assembly steps (`assemble_unit`, `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`) in sequence.  
3. Confirm all delivery prerequisites via inspection.  
4. Submit via `deliver` once all required outputs are present.  

## Retrieved Lessons  
- **core-formation-and-assembly-prerequisites**: Ensures foundational `output:form_core` and `output:assemble_unit` are available for downstream workflows.  
- **dependency-w10-r08**: Establishes the sequence of joint-activation, shaping, calibration, tuning, and packaging as critical for delivery acceptance.  
- **dependency-w10-r20**: Highlights that `package_unit` may be a missing prerequisite for delivery if not explicitly executed.  

## Execution Checklist  
1. Confirm `output:form_core` and `output:treat_core` are already present in starting stock (no action needed).  
2. Run `assemble_unit` to produce `output:assemble_unit` (if not already present).  
3. Run `activate_joint` to produce `output:activate_joint`.  
4. Run `shape_joint` to produce `output:shape_joint`.  
5. Run `calibrate_bench` to produce `output:calibrate_bench`.  
6. Run `tune_unit` to produce `output:tune_unit`.  
7. Run `package_unit` to produce `output:package_unit`.  
8. Use `inspect` to confirm all required outputs (`output:assemble_unit`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are present.  
9. Submit via `deliver` tool to complete the work order.  

## Cautions  
- Avoid reprocessing `form_core` or `treat_core` (already present in starting stock).  
- Ensure operations follow legal reordering rules (independent steps may be reordered, but dependencies like `assemble_unit` must precede packaging).  
- Monitor work units (24 available) to prevent depletion during critical steps.  
- If `deliver` fails, inspect for missing outputs (e.g., `package_unit`) and retry with corrected steps.  

Current observations and environment feedback always override this skill.