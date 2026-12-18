# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-solis by sequentially completing core treatment, joint activation, unit assembly, tuning, and packaging operations.

## Possible Strategies
1. Execute core preparation: `treat_core` → `form_core` (required by dependency-w03-r11)
2. Prepare joints: `shape_joint` → `activate_joint` (per dependency-w03-r08)
3. Assemble unit with core and joints: `assemble_unit`
4. Tune assembled unit: `tune_unit`
5. Package completed unit: `package_unit`
6. Submit via `finish_work_order` after verifying all outputs

## Retrieved Lessons
- **Core treatment prerequisite**: `treat_core` must precede `form_core` (dependency-w03-r11)
- **Joint sequence**: `shape_joint` must complete before `activate_joint` (dependency-w03-r08)
- **Submission requirement**: All outputs must be available before `finish_work_order` (dependency-w03-r18)
- **Work unit management**: 24 units available for 7 processing steps (7 units used, 17 remaining)

## Execution Checklist
1. **Core Treatment**: Call `treat_core` (requires no inputs, produces `output:treat_core`)
2. **Core Formation**: Call `form_core` (requires `output:treat_core` from step 1)
3. **Joint Shaping**: Call `shape_joint` (no inputs required)
4. **Joint Activation**: Call `activate_joint` (requires `output:shape_joint` from step 3)
5. **Unit Assembly**: Call `assemble_unit` (requires `output:form_core` from step 2 and `output:activate_joint` from step 4)
6. **Tuning**: Call `tune_unit` (requires `output:assemble_unit` from step 5)
7. **Packaging**: Call `package_unit` (requires `output:tune_unit` from step 6)
8. **Final Submission**: Call `finish_work_order` (requires all outputs from steps 1-7)

## Cautions
- **Core dependency**: Skip `form_core` only if `output:treat_core` is already available (not applicable here)
- **Joint sequence**: Do not activate joints before shaping (failure in dependency-w03-r17 shows missing prerequisites)
- **Work unit limit**: 24 units available for 7 steps (7 units used, 17 remaining)
- **Submission validation**: Use `inspect` if unsure about output completeness (not used in this trajectory)
- **No redundant steps**: Repeating operations scraps the workpiece (per common_instructions)

Current observations and environment feedback always override this skill.