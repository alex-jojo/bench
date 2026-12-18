# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially processing core preparation, joint activation, unit assembly, tuning, and packaging using available resources.

## Possible Strategies
1. Confirm treated core is available from starting stock
2. Execute form_core to create formed core output
3. Shape and activate joints using shape_joint → activate_joint sequence
4. Tune assembled unit with tune_unit
5. Assemble unit with assemble_unit requiring formed core and calibrated fixture
6. Package final product with package_unit
7. Submit completed product via finish_work_order

## Retrieved Lessons
- **dependency-w04-r19**: Core and joint processing sequence (treat_core → form_core → shape_joint → activate_joint → tune_unit → assemble_unit → package_unit) is required for product-luma acceptance
- **product-assembly-workflow**: Fixed step-ordering (core → joint → tuning → assembly → packaging → delivery) with prerequisite dependencies
- **dependency-w04-r10**: Package_unit must be completed before delivery, and all intermediate outputs are required for submission

## Execution Checklist
1. **Confirm Starting Stock**: Verify 'treat_core' is available (already present)
2. **Form Core**: Run `form_core` (requires 'treat_core') → produces `output:form_core`
3. **Shape Joint**: Run `shape_joint` (no prerequisites) → produces `output:shape_joint`
4. **Activate Joint**: Run `activate_joint` (requires `shape_joint`) → produces `output:activate_joint`
5. **Tune Unit**: Run `tune_unit` (requires `form_core` and `activate_joint`)
6. **Assemble Unit**: Run `assemble_unit` (requires `form_core`, `treat_core`, and `calibrate_bench` from starting stock)
7. **Package Unit**: Run `package_unit` (requires `assemble_unit` output)
8. **Submit Product**: Run `finish_work_order` (requires all outputs: `form_core`, `shape_joint`, `activate_joint`, `tune_unit`, `assemble_unit`, `package_unit`)

## Cautions
- **Fixed Order**: Skip any step and the workpiece is scrapped
- **Resource Management**: 6 work units required (24 available) - monitor remaining calls (32)
- **Prerequisite Checks**: Verify all inputs are available before each step
- **Submission Requirements**: All 6 outputs are mandatory for product-luma acceptance
- **No Redundancy**: Do not reprocess completed operations

Current observations and environment feedback always override this skill.