# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-luma using pre-existing components (formed core, calibrated fixture, activated joint, treated core) and required processing steps.

## Possible Strategies
1. Execute `shape_joint` to produce shaped joint (missing output)
2. Execute `assemble_unit` to create assembly-station output (missing output)
3. Submit completed product-luma via `finish_work_order`

## Retrieved Lessons
- **dependency-w01-r05**: Reuse pre-existing outputs (form_core, activate_joint) and sequence shape_joint → assemble_unit → finish_work_order
- **direct-single-output-processing**: Execute tools for single-output production without prerequisites
- **dependency-w01-r20**: Ensure all required outputs are completed before submission

## Execution Checklist
1. **Verify starting stock**: Confirm form_core, calibrated_fixture, activate_joint, treat_core are present
2. **Process missing outputs**:
   - Run `shape_joint` to produce shaped joint (requires no prerequisites)
   - Run `assemble_unit` to produce assembly-station output (requires no prerequisites)
3. **Final submission**:
   - Use `finish_work_order` to submit product-luma once all required outputs are available

## Cautions
- Do not repeat completed operations (e.g., form_core is already present)
- Monitor remaining work_units (24 available) and calls (32 remaining)
- Ensure all required outputs are available before submission
- Use `finish_work_order` as specified in submission_tool

Current observations and environment feedback always override this skill.