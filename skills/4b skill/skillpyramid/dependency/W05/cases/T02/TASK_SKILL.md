# Sequential Product-Vela Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling a qualified product-vela via sequential core and joint processing, followed by calibration, tuning, and packaging to meet product acceptance criteria.

## Possible Strategies
1. **Core Preparation**: Execute `treat_core` to process raw materials into treated core.
2. **Core Formation**: Apply `form_core` to shape the treated core into a formed core.
3. **Joint Shaping**: Use `shape_joint` to create the required shaped joint from activated joint.
4. **Assembly**: Run `assemble_unit` to combine core and joint components.
5. **Calibration**: Perform `calibrate_bench` to ensure dimensional accuracy.
6. **Tuning**: Execute `tune_unit` to finalize product performance characteristics.
7. **Packaging**: Complete `package_unit` to prepare the product for delivery.

## Retrieved Lessons
- **Hierarchical Sequential Core-Joint Assembly**: Core and joint operations must follow a strict sequence (treat_core → form_core → shape_joint → activate_joint → assemble_unit).
- **Sequential Product Assembly**: Calibration and tuning are required before packaging to meet product-vela acceptance rules.
- **Dependency-w05-r06**: `form_core` and `calibrate_bench` are explicitly required even when `treat_core` is pre-existing in starting stock.

## Execution Checklist
1. **Inspect** to confirm starting stock has no prior processing.
2. **Execute `treat_core`** to generate `output:treat_core`.
3. **Execute `form_core`** to generate `output:form_core`.
4. **Execute `activate_joint`** to generate `output:activate_joint`.
5. **Execute `shape_joint`** to generate `output:shape_joint`.
6. **Execute `assemble_unit`** to generate `output:assemble_unit`.
7. **Execute `calibrate_bench`** to generate `output:calibrate_bench`.
8. **Execute `tune_unit`** to generate `output:tune_unit`.
9. **Execute `package_unit`** to generate `output:package_unit`.
10. **Inspect** to confirm all required outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.
11. **Execute `finish_work_order`** to submit the product for acceptance.

## Cautions
- Do not repeat completed operations; each step is irreversible.
- Ensure work units (24 available) are sufficient for all steps (8 required steps).
- Verify calibration is performed if acceptance rules mandate it.
- If `inspect` reveals missing outputs, re-evaluate the sequence or check for resource constraints.
- The `finish_work_order` tool must be called only after all acceptance criteria are met.