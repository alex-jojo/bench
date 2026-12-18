# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis by sequentially preparing the core and joints, assembling the unit, tuning, packaging, and submitting via the finish_work_order tool.

## Possible Strategies
1. Execute core preparation (treat_core → form_core) using starting stock calibrate_bench
2. Complete joint activation (activate_joint → shape_joint) before assembly
3. Assemble unit with form_core, treat_core, and calibrate_bench
4. Tune assembled unit before packaging
5. Package final product before submission
6. Use finish_work_order for final submission with all required outputs

## Retrieved Lessons
- **Core Preparation**: treat_core must precede form_core (dependency-w04-r18)
- **Joint Activation**: activate_joint requires prior core treatment (dependency-w04-r18)
- **Packaging Requirement**: package_unit is mandatory before submission (dependency-w04-r20)
- **Sequential Processing**: Fixed order of core → joint → assembly → tuning → packaging (product-assembly-workflow)

## Execution Checklist
1. **Core Preparation**: 
   - Confirm treat_core is available (starting stock)
   - Execute form_core (requires treat_core)
   - Verify output:form_core in available_outputs

2. **Joint Activation**: 
   - Execute activate_joint (no prerequisites)
   - Verify output:activate_joint in available_outputs
   - Execute shape_joint (requires activate_joint)
   - Verify output:shape_joint in available_outputs

3. **Assembly**: 
   - Execute assemble_unit (requires form_core, treat_core, calibrate_bench)
   - Verify output:assemble_unit in available_outputs

4. **Tuning**: 
   - Execute tune_unit (no prerequisites)
   - Verify output:tune_unit in available_outputs

5. **Packaging**: 
   - Execute package_unit (requires assemble_unit)
   - Verify output:package_unit in available_outputs

6. **Submission**: 
   - Execute finish_work_order (requires all outputs: form_core, treat_core, activate_joint, shape_joint, assemble_unit, package_unit)
   - Confirm product-solis acceptance criteria met

## Cautions
- Work units are limited (24 total); prioritize essential steps
- Do not skip packaging (package_unit) before submission
- Ensure all prerequisites are available before executing each step
- Avoid repeating completed operations to prevent workpiece scrap
- Use finish_work_order for submission, not deliver
- Verify all outputs are in available_outputs before proceeding