# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core preparation, joint processing, assembly, tuning, packaging, and delivery in a standardized sequence.

## Possible Strategies
1. Execute core preparation (form_core) using the treated core from starting stock
2. Calibrate the bench for precision operations
3. Shape and activate joints for assembly
4. Assemble unit with treated core and calibrated fixture
5. Tune assembled unit for quality
6. Package completed unit before delivery
7. Submit for delivery acceptance

## Retrieved Lessons
- **Core Preparation**: Treat_core is already available, but form_core must be executed first (dependency-w04-r10)
- **Packaging Requirement**: Package_unit is mandatory before deliver (dependency-w04-r20)
- **Fixed Order**: Core → Joint → Tuning → Assembly → Packaging → Delivery (product-assembly-workflow)

## Execution Checklist
1. **Verify Treated Core**: Confirm 'treat_core' is available from starting stock
2. **Form Core**: Run `form_core` (requires 1 work unit)
3. **Calibrate Bench**: Run `calibrate_bench` (requires 1 work unit)
4. **Shape Joint**: Run `shape_joint` (requires 1 work unit)
5. **Activate Joint**: Run `activate_joint` (requires 1 work unit)
6. **Assemble Unit**: Run `assemble_unit` (requires form_core, treat_core, calibrate_bench)
7. **Tune Unit**: Run `tune_unit` (requires 1 work unit)
8. **Package Unit**: Run `package_unit` (requires 1 work unit)
9. **Deliver**: Use `deliver` tool with all required outputs and starting stock

## Cautions
- Ensure all required inputs are available before processing
- Do not skip packaging (package_unit) before delivery
- Monitor remaining work units (24 available) and calls (32 remaining)
- Avoid repeating completed operations to prevent workpiece scrap
- Verify available_outputs after each step using `inspect`
Current observations and environment feedback always override this skill.