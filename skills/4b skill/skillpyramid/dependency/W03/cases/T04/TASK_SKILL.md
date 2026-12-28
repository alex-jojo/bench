# Product-Luma Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package the treated core into a qualified product-luma by executing sequential processing steps and validating all required outputs before submission.

## Possible Strategies
1. **Start with pre-supplied treated core** (already available in starting stock).  
2. **Execute assembly** to create the assembled unit.  
3. **Tune** the assembled unit to meet qualification criteria.  
4. **Package** the tuned unit for delivery.  
5. **Submit** the packaged product-luma via `finish_work_order` after validating all outputs.  

This strategy leverages the availability of the treated core and follows the sequential processing logic from the retrieved workflows.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Ensures sequential processing and prerequisite checks.  
- **sequential-assembly-validation-workflow**: Emphasizes validating outputs at each step before proceeding.  
- **dependency-w03-r08**: Confirms that the treated core is pre-supplied and does not require reprocessing.  

## Execution Checklist
1. **Verify starting stock**: Confirm `treat_core` is available (already present).  
2. **Assemble unit**: Run `assemble_unit` to generate `output:assemble_unit`.  
3. **Tune unit**: Run `tune_unit` to generate `output:tune_unit`.  
4. **Package unit**: Run `package_unit` to generate `output:package_unit`.  
5. **Inspect outputs**: Use `inspect` to confirm all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present and valid.  
6. **Submit product**: Use `finish_work_order` to submit the packaged product-luma for acceptance.  

**Key checks**:  
- Ensure no redundant operations (e.g., re-running `treat_core`).  
- Confirm sufficient work units (24 available) and remaining calls (32).  
- Validate all outputs in the acceptance rule (`product-luma`) are present.  

## Cautions
- **No redundant steps**: Skipping `assemble_unit` or `package_unit` will fail submission.  
- **Resource monitoring**: Track work units and calls to avoid overuse.  
- **Failure handling**: If any step fails, the workpiece is scrapped.  
- **Order dependency**: Steps must follow `assemble_unit` → `tune_unit` → `package_unit`.  

Current observations and environment feedback always override this skill.