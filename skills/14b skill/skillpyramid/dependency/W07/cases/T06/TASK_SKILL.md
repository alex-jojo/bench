# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task targeting the assembly-station output (output:assemble_unit) with pre-present treated core.

## Possible Strategies
Based on observed dependencies, execute core-formation, joint-shaping, and joint-activation steps before assembly. Direct assembly may fail without these prerequisites.

## Retrieved Lessons
- **dependency-w07-r05**: Confirmed that `assemble_unit` requires `treat_core`, `form_core`, `activate_joint`, and `shape_joint` in sequence. Even with pre-present `treat_core`, other steps are needed.
- **sequential-product-assembly-delivery**: Validates that assembly requires sequential processing of core and joint operations before final assembly.

## Execution Checklist
1. **Verify available outputs** using `inspect` to confirm `output:treat_core` is present and no other required outputs exist.
2. **Form core** if missing: Execute `form_core` (consumes 1 work unit).
3. **Shape joint**: Execute `shape_joint` (consumes 1 work unit).
4. **Activate joint**: Execute `activate_joint` (consumes 1 work unit).
5. **Assemble unit**: Execute `assemble_unit` (consumes 1 work unit).
6. **Submit**: Use `finish_work_order` to confirm completion.

## Cautions
- Direct execution of `assemble_unit` without prior `form_core`, `shape_joint`, and `activate_joint` may fail due to missing prerequisites.
- Repeating steps after successful completion will scrap the workpiece.
- Always verify intermediate outputs via `inspect` before proceeding to avoid errors.

Current observations and environment feedback always override this skill.