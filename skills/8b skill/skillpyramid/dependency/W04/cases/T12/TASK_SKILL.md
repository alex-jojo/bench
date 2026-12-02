# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing core preparation, joint shaping, unit assembly, packaging, and tuning steps, then submitting via `finish_work_order`.

## Possible Strategies
1. Confirm pre-existing core and joint components from starting_stock
2. Execute required shaping and assembly operations
3. Package and tune the assembled unit
4. Submit final product via designated submission tool

## Retrieved Lessons
- **Core Preparation**: Use `core-preparation-sequence` to ensure treated/formed core (already present in starting_stock) precedes joint operations
- **Joint Shaping**: `shape_joint` must be executed after `activate_joint` (both present in starting_stock)
- **Assembly Requirements**: `assemble_unit` requires shaped joint and formed core (both available)
- **Submission Protocol**: Use `finish_work_order` for product-luma targets, not `deliver`

## Execution Checklist
1. **Verify Starting Stock**: Confirm `form_core`, `calibrate_bench`, `activate_joint`, and `treat_core` are present (already in starting_stock)
2. **Execute Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (required for assembly)
3. **Assemble Unit**: Run `assemble_unit` using `output:shape_joint` and `output:form_core`
4. **Package Unit**: Run `package_unit` on assembled unit to finalize product
5. **Tune Unit**: Run `tune_unit` for quality assurance
6. **Final Submission**: Use `finish_work_order` to submit complete product-luma

## Cautions
- Ensure all required outputs (`assemble_unit`, `package_unit`, `tune_unit`) are in `available_outputs` before submission
- Do not skip `shape_joint` even though `activate_joint` is present
- Verify work unit balance (starting at 24, remaining calls at 32)
- Avoid redundant processing of pre-existing components
Current observations and environment feedback always override this skill.