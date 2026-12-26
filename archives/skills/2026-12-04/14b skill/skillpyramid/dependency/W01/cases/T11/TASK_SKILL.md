# Product Delivery Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential product assembly for delivery when starting stock includes treated/formed core outputs but requires completing interdependent processing steps (assemble, tune, package) before submission.  

## Possible Strategies  
Follow a sequential workflow leveraging pre-existing core outputs, then execute missing steps in required order (activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit) to satisfy delivery acceptance rules.  

## Retrieved Lessons  
- **sequential-product-assembly-schema**: Provides the high-level framework for sequential product assembly with interdependent outputs.  
- **dependency-w01-r09**: Confirms product-nova requires form_core (already present), activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit in sequence.  
- **product-assembly-workflow**: Validates that calibration (calibrate_bench) must precede assembly (assemble_unit).  
- **dependency-w01-r03**: Highlights that direct activation (activate_joint) is valid when no prior processing exists for the target.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `output:form_core` and `output:treat_core` are present (per initial observation).  
2. **Execute Missing Steps in Order**:  
   - Run `activate_joint` (requires no inputs; produces `output:activate_joint`).  
   - Run `shape_joint` (requires `output:activate_joint`; produces `output:shape_joint`).  
   - Run `calibrate_bench` (no inputs; produces `output:calibrate_bench`).  
   - Run `assemble_unit` (requires `output:shape_joint` and `output:calibrate_bench`; produces `output:assemble_unit`).  
   - Run `tune_unit` (requires `output:assemble_unit`; produces `output:tune_unit`).  
   - Run `package_unit` (requires `output:tune_unit`; produces `output:package_unit`).  
3. **Final Inspection**: Use `inspect` to confirm all required outputs (`output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.  
4. **Submit via Deliver**: Use `deliver` tool to submit the product when all acceptance rules are satisfied.  

## Cautions  
- Repeating completed operations (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Ensure `calibrate_bench` precedes `assemble_unit` to avoid invalid assembly.  
- Work units (24 available) and calls (32 remaining) are sufficient for the sequence, but monitor usage to avoid exceeding limits.  
- If `inspect` reveals missing prerequisites at any step, halt and resolve dependencies before proceeding.  

Current observations and environment feedback always override this skill.