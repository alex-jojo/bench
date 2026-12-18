# Product-Luma Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by executing core formation, joint activation, assembly, tuning, and packaging in sequence, ensuring all required outputs are available before submission.

## Possible Strategies
1. Confirm starting stock via inspection (no prior processing)
2. Execute core formation and treatment
3. Shape and activate joints
4. Assemble unit from treated core and activated joint
5. Tune assembled unit
6. Package final product
7. Submit completed product-luma using `finish_work_order`

## Retrieved Lessons
- **Core Formation**: Use `form_core` directly when prerequisites are confirmed (dependency-w09-r05)
- **Joint Preparation**: Execute `shape_joint` and `activate_joint` sequentially (dependency-w09-r12, dependency-w09-r07)
- **Assembly Sequence**: Require `form_core` and `activate_joint` before `assemble_unit` (dependency-w09-r05)
- **Direct Execution**: Always verify prerequisites via `inspect` before tool execution (direct-tool-execution)

## Execution Checklist
1. **Inspect** workpiece to confirm starting stock (no prior processing)
2. **Execute `form_core`** to produce `output:form_core`
3. **Inspect** to verify `output:form_core` is available
4. **Execute `treat_core`** to produce `output:treat_core`
5. **Inspect** to confirm `output:treat_core` is available
6. **Execute `shape_joint`** to produce `output:shape_joint`
7. **Inspect** to verify `output:shape_joint` is available
8. **Execute `activate_joint`** to produce `output:activate_joint`
9. **Inspect** to confirm `output:activate_joint` is available
10. **Execute `assemble_unit`** using `form_core` and `activate_joint`
11. **Inspect** to verify `output:assemble_unit` is available
12. **Execute `calibrate_bench`** to produce `output:calibrate_bench`
13. **Inspect** to confirm `output:calibrate_bench` is available
14. **Execute `tune_unit`** to produce `output:tune_unit`
15. **Inspect** to verify `output:tune_unit` is available
16. **Execute `package_unit`** to produce `output:package_unit`
17. **Inspect** to confirm all required outputs are available
18. **Submit** via `finish_work_order` for product-luma acceptance

## Cautions
- **Prerequisite Validation**: Always inspect before executing tools to avoid `missing_processing_prerequisite`
- **Work Unit Tracking**: Monitor remaining work units (initially 24) to avoid exceeding limits
- **Submission Tool**: Use `finish_work_order` for product-luma targets, not `deliver`
- **Sequential Dependency**: `form_core` and `activate_joint` must precede `assemble_unit`
- **No Redundancy**: Do not repeat tool executions after successful completion
Current observations and environment feedback always override this skill.