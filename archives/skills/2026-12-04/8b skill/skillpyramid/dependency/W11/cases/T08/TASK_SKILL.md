# Product-Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-orion by completing required processing steps using available starting stock and submitting via the designated tool.

## Possible Strategies
1. Execute `shape_joint` first to satisfy its prerequisite `activate_joint` (already in starting stock)
2. Follow with `calibrate_bench` to prepare the fixture
3. Complete `tune_unit` for final adjustments
4. Submit via `finish_work_order` once all required outputs are available

## Retrieved Lessons
- **dependency-w11-r07**: product-orion requires `shape_joint`, `calibrate_bench`, and `tune_unit` with pre-existing `activate_joint`
- **dependency-w11-r08**: Valid sequence `shape_joint → calibrate_bench → tune_unit` confirms minimal viable path
- **dependency-w11-r12**: `shape_joint` requires `activate_joint` (already present in starting stock)
- **dependency-w11-r02**: `form_core` and `treat_core` are already available in starting stock

## Execution Checklist
- [ ] Confirm `activate_joint` is present in starting stock (already verified)
- [ ] Run `shape_joint` to produce `output:shape_joint` (requires `activate_joint`)
- [ ] Run `calibrate_bench` to produce `output:calibrate_bench`
- [ ] Run `tune_unit` to produce `output:tune_unit`
- [ ] Verify all required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`, and `activate_joint`) are available
- [ ] Submit via `finish_work_order` when product-orion acceptance criteria are met

## Cautions
- Work units are limited (24 total) - 3 units will be consumed by required steps
- Do not repeat completed operations or attempt processing with missing prerequisites
- Submission requires all product-orion outputs to be available
- Avoid unnecessary steps like `assemble_unit` or `package_unit` not required for this deliverable

Current observations and environment feedback always override this skill.