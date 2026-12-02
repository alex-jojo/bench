# Product-Vela Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `product-vela` by completing the required outputs `shape_joint` and `calibrate_bench`, then submitting via `finish_work_order`.

## Possible Strategies
1. Use `shape_joint` to generate the shaped joint (requires `activate_joint` from starting stock)
2. Inspect to verify intermediate state compliance
3. Calibrate the bench to produce `calibrate_bench`
4. Submit the product via `finish_work_order`

## Retrieved Lessons
- **shape-joint**: Requires `output:activate_joint` in starting_stock to produce `output:shape_joint`
- **dependency-w06-r06**: Confirmed that `shape_joint` and `calibrate_bench` suffice for `product-vela` acceptance
- **inspect**: Mandatory for state validation even if not explicitly required by the acceptance rule

## Execution Checklist
- **Check starting_stock contains `output:activate_joint`**
- **Run `shape_joint`** to produce `output:shape_joint`
- **Run `inspect`** to verify `output:shape_joint` availability
- **Run `calibrate_bench`** to produce `output:calibrate_bench`
- **Run `finish_work_order`** to submit product-vela

## Cautions
- Repeating any completed operation will scrap the workpiece
- Requires `output:activate_joint` in starting_stock
- `inspect` is mandatory for state validation
- Ensure both `shape_joint` and `calibrate_bench` are available before submission

Current observations and environment feedback always override this skill.