# Product-Nova Assembly, Tuning, and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential assembly, tuning, and packaging workflows to produce a qualified product-nova using pre-supplied core components (treated core, activated joint, formed core).

## Possible Strategies
1. Use pre-supplied core components (treated core, activated joint, formed core) as inputs for assembly.
2. Execute assemble_unit → tune_unit → package_unit in sequence to meet product-nova acceptance criteria.
3. Submit via finish_work_order once all required outputs are generated.

## Retrieved Lessons
- **Sequential-Core-Assembly-Pattern**: Core components (treated core, formed core) are reused for assembly, followed by tuning and packaging.
- **Dependency-W02-R07**: Product-nova requires assemble_unit, tune_unit, and package_unit outputs. Reuse pre-existing form_core and calibrate_bench where applicable.
- **Dependency-W02-R04**: Activated joint in starting stock allows direct use of shape_joint (though not required here).

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` using pre-supplied formed core and activated joint.
2. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit` using the assembled unit from step 1.
3. **Package Unit**: Run `package_unit` to produce `output:package_unit` using the tuned unit from step 2.
4. **Submit**: Use `finish_work_order` to complete the work order once all required outputs are generated.

## Cautions
- Ensure `work_units` are sufficient for all steps (3 units required for assemble/tune/package).
- Do not repeat completed operations (e.g., shape_joint is already in starting stock).
- Verify that `assemble_unit`, `tune_unit`, and `package_unit` outputs are present before submission.
- If `inspect` reveals missing prerequisites, adjust the sequence accordingly.

Current observations and environment feedback always override this skill.