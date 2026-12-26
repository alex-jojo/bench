# Product-Vela Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly for a qualified product-vela requiring core treatment, joint shaping, and unit assembly.

## Possible Strategies
Sequence core treatment, joint shaping, unit assembly, tuning, and packaging to meet product-vela requirements using existing activated joint and treated core outputs.

## Retrieved Lessons
- **dependency-w05-r06**: Confirmed that `form_core`, `calibrate_bench`, and `treat_core` (already present) are required for product-vela acceptance.
- **dependency-w05-r10**: Validated that `shape_joint` (from `activate_joint`) and `assemble_unit` are necessary for product delivery.
- **dependency-w05-r04**: Confirmed `shape_joint` directly produces `output:shape_joint` from `output:activate_joint`.

## Execution Checklist
1. **Inspect** to confirm availability of `output:activate_joint` and `output:treat_core` in starting stock.
2. **Run `form_core`** to generate `output:form_core` (required for product-vela).
3. **Run `calibrate_bench`** to produce `output:calibrate_bench` (required for product-vela).
4. **Run `shape_joint`** to convert `output:activate_joint` into `output:shape_joint`.
5. **Run `assemble_unit`** using `output:form_core` and `output:shape_joint` to create the assembled unit.
6. **Run `tune_unit`** and **`package_unit`** (if required by acceptance rules).
7. **Inspect** to verify all required outputs are available.
8. **Submit** via `finish_work_order` when all acceptance criteria are met.

## Cautions
- Ensure no duplicate processing of already completed steps (e.g., re-running `treat_core` would scrap the workpiece).
- Verify work unit availability before executing new operations (24 units available, 32 calls remaining).
- Confirm submission tool (`finish_work_order`) matches required output type (`product-vela`).

Current observations and environment feedback always override this skill.