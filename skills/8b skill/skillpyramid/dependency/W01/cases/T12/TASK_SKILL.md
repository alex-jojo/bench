# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using pre-existing formed core, calibrated fixture, activated joint, and treated core from starting stock, following optimal processing order within resource constraints.

## Possible Strategies
1. Verify pre-existing outputs: formed_core, calibrated_fixture, activated_joint, treated_core
2. Execute missing processing steps: shape_joint → assemble_unit
3. Submit completed product via finish_work_order

## Retrieved Lessons
- **dependency-w01-r05**: Critical sequence form_core → activate_joint → shape_joint → assemble_unit (but form_core/activate_joint are already present)
- **dependency-w01-r02**: Direct form_core usage when treat_core is present (already satisfied)
- **dependency-w01-r06**: Calibrated_fixture validation via inspection (already present)
- **dependency-w01-r09**: Assembly requires shaped joint and formed core (both needed here)

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock (formed_core, calibrated_fixture, activated_joint, treated_core)
2. **Run shape_joint** (requires activated_joint from starting_stock)
3. **Run assemble_unit** (requires formed_core and shaped_joint)
4. **Submit** via finish_work_order once product-luma outputs are complete

## Cautions
- Ensure no missing prerequisites for shape_joint or assemble_unit
- Monitor work_units (24 available) - shape_joint (1), assemble_unit (1), finish_work_order (0)
- Verify submission_tool compatibility with product-luma acceptance rule
- Avoid repeating completed operations to prevent workpiece scrap
- Confirm all required outputs for product-luma are available before final submission

Current observations and environment feedback always override this skill.