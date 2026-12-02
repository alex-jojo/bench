# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by executing required processing steps in the correct order, leveraging pre-supplied inputs and available tools.

## Possible Strategies
1. Confirm `treat_core` and `activate_joint` are in starting_stock via inspection
2. Execute `form_core` to create formed core from treated core
3. Run `assemble_unit` using formed core and treated core
4. Submit assembled product via `finish_work_order` for local completion

## Retrieved Lessons
- **Direct Tool Application**: Use `form_core` directly when `treat_core` is available in starting_stock
- **Core Formation Dependency**: `form_core` is required before `assemble_unit` for product-luma acceptance
- **Submission Rule**: Use `finish_work_order` for local orders targeting `product-luma`

## Execution Checklist
1. **Inspect** to confirm `treat_core` and `activate_joint` are in starting_stock
2. **Run `form_core`** (input: `treat_core` → output: `form_core`)
3. **Run `assemble_unit`** (inputs: `form_core` + `treat_core` → output: `assemble_unit`)
4. **Submit** using `finish_work_order` for product-luma acceptance

## Cautions
- Ensure `treat_core` is explicitly present in starting_stock before executing `form_core`
- Do not skip `form_core` as it is a required prerequisite for `assemble_unit`
- Single-use operations: Repeating any step after success scraps the workpiece
- Verify all required outputs are in `available_outputs` before submission

Current observations and environment feedback always override this skill.