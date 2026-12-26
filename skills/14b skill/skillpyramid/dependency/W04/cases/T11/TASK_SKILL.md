# Product Delivery Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Execute minimal-step assembly and delivery of a manufactured product when core/joint components are pre-treated, leveraging existing outputs to meet acceptance rules.  

## Possible Strategies  
1. Confirm availability of required pre-treated core/joint outputs (treated core, activated joint) from starting_stock.  
2. Complete missing joint-shaping (shape_joint) to satisfy assembly prerequisites.  
3. Execute assembly (assemble_unit) using all available core/joint outputs.  
4. Perform tuning (tune_unit) and packaging (package_unit) in sequence.  
5. Submit via deliver tool once all delivery acceptance outputs are complete.  

## Retrieved Lessons  
- **product-assembly-workflow**: Standard sequential processing for core/joint components (shape_joint → assemble_unit → tune_unit → package_unit → deliver).  
- **dependency-w04-r10**: Delivery workflow requires activate_joint, shape_joint, assemble_unit, tune_unit, and package_unit outputs.  
- **dependency-w04-r16**: package_unit requires assemble_unit output as a prerequisite.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm treated_core, activated_joint, and formed_core are present (per initial observation).  
2. **Shape Joint**: If `output:shape_joint` is missing, execute `shape_joint` (required for assemble_unit).  
3. **Assemble Unit**: Run `assemble_unit` (requires activate_joint, shape_joint, treat_core, form_core).  
4. **Tune Unit**: Execute `tune_unit` (no prerequisites listed, but must precede packaging).  
5. **Package Unit**: Run `package_unit` (requires assemble_unit output).  
6. **Deliver**: Use `deliver` tool when all outputs (shape_joint, assemble_unit, tune_unit, package_unit) are present.  

## Cautions  
- Repeating completed operations (e.g., re-running treat_core) will scrap the workpiece.  
- Ensure assemble_unit completes before package_unit (per dependency-w04-r16).  
- Delivery requires all five outputs: activate_joint, shape_joint, assemble_unit, tune_unit, package_unit.  

Current observations and environment feedback always override this skill.