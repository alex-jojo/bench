# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by sequentially shaping the joint, assembling the unit, tuning the system, and packaging the final product using pre-existing treated core, activated joint, and formed core outputs.

## Possible Strategies
1. Confirm starting stock completeness (treated core, activated joint, formed core) via inspection.
2. Shape the joint directly from the pre-existing activated joint output.
3. Assemble the unit using the shaped joint and formed core.
4. Tune the assembled unit for quality.
5. Package the final product.
6. Submit for delivery acceptance using `finish_work_order`.

## Retrieved Lessons
- **Dependency-w01-r05**: The sequence `form_core → activate_joint → shape_joint → assemble_unit` is critical for product-luma, but `form_core` and `activate_joint` are already present in starting stock.
- **Dependency-w01-r04**: `shape_joint` can be executed directly from `activate_joint` without intermediate steps.
- **Dependency-w01-r09**: `assemble_unit` requires the shaped joint and formed core, which are both available. `tune_unit` and `package_unit` are necessary for final quality and delivery readiness.

## Execution Checklist
- **Inspect**: Confirm `treated_core`, `activate_joint`, and `form_core` are present in starting stock.
- **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` using the pre-existing `activate_joint`.
- **Assemble Unit**: Run `assemble_unit` with `shape_joint` and `form_core` to produce `output:assemble_unit`.
- **Tune Unit**: Run `tune_unit` to produce `output:tune_unit` and refine the assembled unit.
- **Package Unit**: Run `package_unit` to produce `output:package_unit` and finalize the product.
- **Submit**: Use `finish_work_order` to submit the completed product-luma once all required outputs are available.

## Cautions
- Ensure all prerequisites are met before each operation; skipping steps may result in incomplete outputs.
- Avoid redundant processing (e.g., re-running `shape_joint` or `assemble_unit`) to prevent workpiece scrapping.
- Verify resource availability (work units) before executing high-cost operations like `tune_unit` or `package_unit`.

Current observations and environment feedback always override this skill.