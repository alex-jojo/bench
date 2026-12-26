# Product Delivery Core-Joint Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery through sequential core treatment, joint activation, assembly, and packaging, reusing foundational operations to minimize resource expenditure  

## Possible Strategies  
1. Reuse core-treatment-activation-validation to establish prerequisite outputs (`output:treat_core`, `output:activate_joint`)  
2. Execute core-forming (`form_core`) using validated `treat_core`  
3. Shape joints (`shape_joint`) using validated `activate_joint`  
4. Calibrate fixtures, tune units, and assemble components in sequence  
5. Package the final product and submit via `deliver`  

## Retrieved Lessons  
- **dependency-w12-r10** confirms that `output:activate_joint` must be present in starting stock or validated via reuse, and that `deliver` requires `output:package_unit` and all intermediate outputs  
- **dependency-w12-r02** establishes that `form_core` requires prior `treat_core` validation  
- **dependency-w12-r07** confirms that `assemble_unit` depends on completed `form_core` and `shape_joint`  

## Execution Checklist  
1. **Reuse core-treatment-activation-validation** to ensure availability of `output:treat_core` and `output:activate_joint` (prerequisite for downstream operations)  
2. **Execute `form_core`** to produce `output:form_core` (requires `output:treat_core`)  
3. **Execute `shape_joint`** to produce `output:shape_joint` (requires `output:activate_joint`)  
4. **Run `calibrate_bench`** to produce `output:calibrate_bench`  
5. **Execute `tune_unit`** to produce `output:tune_unit`  
6. **Run `assemble_unit`** to produce `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`)  
7. **Execute `package_unit`** to produce `output:package_unit` (requires all prior outputs)  
8. **Submit via `deliver`** to finalize delivery (requires all acceptance rule outputs)  

## Cautions  
- **Single-use operations**: Repeating any step (e.g., `form_core`) after completion will scrap the workpiece  
- **Resource limits**: Ensure work_units (24 available) are sufficient for all required steps (7 steps max)  
- **Dependency validation**: Confirm `output:treat_core` and `output:activate_joint` are available before proceeding to `form_core`/`shape_joint`  
- **Call efficiency**: Avoid redundant inspections; use `inspect` only when verifying critical dependencies  
- **Submission timing**: Use `deliver` only after all acceptance rule outputs are confirmed via inspection  

Current observations and environment feedback always override this skill.