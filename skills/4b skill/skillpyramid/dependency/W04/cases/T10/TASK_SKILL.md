# Sequential Core-Activation and Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a toolchain workflow to produce a qualified product using the treated core as starting stock, ensuring all required outputs are generated in sequence and submitted via the deliver tool.

## Possible Strategies
1. **Start with pre-existing outputs**: Use the treated core (from starting_stock) as the initial input.  
2. **Execute core-forming**: Run `form_core` to generate the formed core.  
3. **Activate joint**: Use `activate_joint` to produce the activated joint.  
4. **Shape joint**: Run `shape_joint` to create the shaped joint.  
5. **Assemble unit**: Complete `assemble_unit` to combine components.  
6. **Tune unit**: Run `tune_unit` to finalize adjustments.  
7. **Package unit**: Use `package_unit` to prepare the product for delivery.  
8. **Deliver**: Submit the product via `deliver` when all outputs are validated.  

## Retrieved Lessons
- **sequential-toolchain-execution-for-product-completion**: Follow dependency rules to ensure outputs are generated in the correct order.  
- **dependency-w04-r04**: Required outputs include `form_core`, `treat_core`, `activate_joint`, and `shape_joint`.  
- **dependency-w04-r08**: Pre-existing outputs (e.g., `treat_core`, `form_core`) reduce redundant processing.  
- **dependency-w04-r10**: Minimal steps are prioritized to avoid resource waste.  

## Execution Checklist
1. **Check starting_stock**: Confirm `treat_core` is available.  
2. **Run form_core**: Execute `form_core` to generate `output:form_core`.  
3. **Inspect**: Verify `output:form_core` is available.  
4. **Run activate_joint**: Execute `activate_joint` to generate `output:activate_joint`.  
5. **Inspect**: Confirm `output:activate_joint` is available.  
6. **Run shape_joint**: Execute `shape_joint` to generate `output:shape_joint`.  
7. **Inspect**: Validate `output:shape_joint` is available.  
8. **Run assemble_unit**: Execute `assemble_unit` to generate `output:assemble_unit`.  
9. **Inspect**: Confirm `output:assemble_unit` is available.  
10. **Run tune_unit**: Execute `tune_unit` to generate `output:tune_unit`.  
11. **Inspect**: Validate `output:tune_unit` is available.  
12. **Run package_unit**: Execute `package_unit` to generate `output:package_unit`.  
13. **Inspect**: Confirm `output:package_unit` is available.  
14. **Deliver**: Submit via `deliver` when all required outputs are present.  

## Cautions
- **Prerequisite checks**: Ensure all inputs for each step are available before proceeding.  
- **Avoid repetition**: Reusing completed operations scraps the workpiece.  
- **Order dependency**: Steps must follow the sequence outlined to meet acceptance rules.  
- **Resource management**: Track work units and calls to avoid exceeding limits.  
- **Inspect after each step**: Confirm outputs are available to prevent irreversible failures.  

Current observations and environment feedback always override this skill.