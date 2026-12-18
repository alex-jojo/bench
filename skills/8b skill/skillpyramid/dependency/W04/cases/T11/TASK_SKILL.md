# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing core and joint components, assembling the unit, tuning and packaging it, then delivering the final product using required outputs from starting stock.

## Possible Strategies
1. Confirm starting stock includes treated_core, activated_joint, and formed_core
2. Calibrate the bench to produce calibrated fixture (required for assembly)
3. Assemble unit using form_core, treat_core, and calibrated fixture
4. Tune the assembled unit
5. Package the tuned unit before delivery
6. Submit the packaged product for delivery acceptance

## Retrieved Lessons
- **Core Preparation**: treat_core → form_core (already present in starting stock)
- **Joint Activation**: activate_joint → shape_joint (activated_joint already present)
- **Calibration Dependency**: calibrate_bench required for assembly (not in starting stock)
- **Packaging Requirement**: package_unit must precede deliver (confirmed by dependency-w04-r20)
- **Tuning Requirement**: tune_unit must be performed after core/joint processing

## Execution Checklist
1. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench` (required for assembly)
2. **Assemble Unit**: Run `assemble_unit` requiring `form_core`, `treat_core`, and `calibrate_bench`
3. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`
4. **Package Unit**: Run `package_unit` to produce `output:package_unit` (mandatory for delivery)
5. **Deliver**: Use `deliver` tool with all required outputs: `treat_core`, `form_core`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`

## Cautions
- Ensure all processing steps are completed before packaging
- Monitor work unit consumption (4 units required for core sequence)
- Verify deliver tool is correctly specified (submission_tool: deliver)
- Do not skip calibrate_bench if not already present in starting stock
- Confirm all outputs are available in available_outputs before proceeding to next step