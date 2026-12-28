# Sequential Core-Assembly Workflow Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable workflow for producing and delivering a qualified product through core processing, assembly, and final packaging, leveraging pre-supplied starting stock and required toolchain steps.

## Possible Strategies
1. **Core Processing**: Begin with form_core (requires treated core from starting stock) to generate formed core.  
2. **Joint Preparation**: Run activate_joint to produce activated joint (required for shape_joint).  
3. **Joint Shaping**: Use shape_joint with activated joint to create shaped joint.  
4. **Assembly**: Execute assemble_unit, then tune_unit to finalize unit functionality.  
5. **Packaging**: Run package_unit to prepare product for delivery.  
6. **Submission**: Use deliver to submit the completed product.

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Core steps (form_core → shape_joint) must precede assembly (assemble_unit → tune_unit → package_unit).  
- **dependency-w02-r02**: Directly apply form_core when treated core is available.  
- **dependency-w02-r01**: Treat_core is only required if the target is the treated core itself.  

## Execution Checklist
1. **Check Starting Stock**: Confirm treated core is available.  
2. **Run activate_joint**: Produce activated_joint (required for shape_joint).  
3. **Run form_core**: Use treated core to generate formed_core.  
4. **Run shape_joint**: Apply activated_joint to create shaped_joint.  
5. **Run assemble_unit**: Assemble core with shaped joint.  
6. **Run tune_unit**: Tune assembled unit for functionality.  
7. **Run package_unit**: Package tuned unit for delivery.  
8. **Submit via deliver**: Use `deliver` when all required outputs are present.  

## Cautions
- **Resource Management**: Monitor work units (start with 24) and remaining calls (start with 32).  
- **Prerequisite Checks**: Ensure activated_joint is available before shape_joint.  
- **No Redundancy**: Skip steps not required by the product’s acceptance rules (e.g., calibrate_bench is optional).  
- **Final Submission**: Only use `deliver` when all outputs in the acceptance rule are met.  

Current observations and environment feedback always override this skill.