# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-assembly workflow for product-luma when core and joint components are partially preprocessed

## Possible Strategies
Follow sequential processing: 
1. Verify pre-existing core and joint outputs
2. Execute required assembly operations
3. Perform tuning and packaging
4. Submit completed product

## Retrieved Lessons
- From dependency-w04-r05: Assemble Product-Luma requires sequential core/joint processing followed by assemble_unit
- From product-assembly-workflow: Standard manufacturing sequence includes core/joint treatment, assembly, tuning, packaging
- From dependency-w04-r19: Product-luma requires additional outputs beyond initial core/joint processing

## Execution Checklist
1. Use `inspect` to confirm availability of:
   - output:form_core
   - output:treat_core
   - output:activate_joint
   - output:calibrate_bench

2. Execute `shape_joint` to produce required output:shape_joint (missing in starting stock)

3. Execute `assemble_unit` to produce output:assemble_unit (requires all core/joint outputs)

4. Execute `tune_unit` to produce output:tune_unit (standard manufacturing step)

5. Execute `package_unit` to produce output:package_unit (final preparation for submission)

6. Use `inspect` to confirm all required outputs are present:
   - output:form_core
   - output:treat_core
   - output:activate_joint
   - output:shape_joint
   - output:assemble_unit
   - output:tune_unit
   - output:package_unit

7. Submit using `finish_work_order` when all acceptance rule outputs are complete

## Cautions
- Never repeat completed operations (will scrap workpiece)
- Verify work units sufficient for remaining steps (24 available)
- Confirm all prerequisites are met before submitting
- Avoid using deliver tool (submission tool is finish_work_order)
- Inspect after each critical step to validate output availability

Current observations and environment feedback always override this skill.