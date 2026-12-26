# Product Delivery Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential product assembly and delivery when foundational outputs (treated core, formed core, activated joint, shaped joint) are pre-stocked, requiring completion of calibration, assembly, tuning, and packaging steps before delivery.  

## Possible Strategies  
1. Confirm pre-stocked outputs meet assembly requirements via `inspect`.  
2. Execute missing steps in sequence: `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`.  
3. Verify all product acceptance criteria are met via `inspect`.  
4. Submit completed product using `deliver` tool.  

## Retrieved Lessons  
- **sequential-product-assembly-schema**: Confirms interdependent output requirements (e.g., calibration must precede assembly).  
- **product-assembly-workflow**: Establishes prerequisite sequencing (e.g., `calibrate_bench` before `assemble_unit`).  
- **dependency-w01-r09**: Highlights resource constraints and pre-stocked outputs (e.g., `output:form_core` and `output:activate_joint` already present).  

## Execution Checklist  
1. **Inspect** to confirm available outputs (`output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`) and remaining work units (24).  
2. **Calibrate bench** (`calibrate_bench`) if `output:calibrate_bench` is not present.  
3. **Assemble unit** (`assemble_unit`) to produce `output:assemble_unit`.  
4. **Tune unit** (`tune_unit`) to produce `output:tune_unit`.  
5. **Package unit** (`package_unit`) to produce `output:package_unit`.  
6. **Inspect** again to confirm all required outputs are present (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`).  
7. **Deliver** using the `deliver` tool to submit the completed product.  

## Cautions  
- Avoid repeating operations (e.g., re-running `form_core` or `shape_joint`) as this would scrap the workpiece.  
- Ensure sufficient work units remain for required processing (24 available, 6 used in prior steps).  
- Verify all delivery acceptance rules are satisfied (e.g., `output:package_unit` must be present before delivery).  

Current observations and environment feedback always override this skill.