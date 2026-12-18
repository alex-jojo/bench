# Product Delivery Workflow with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using preexisting treated_core and formed_core outputs through sequential tool execution.

## Possible Strategies
1. Execute shape_joint and calibrate_bench to generate required prerequisites
2. Assemble unit using formed_core and shaped_joint
3. Tune assembled unit for quality
4. Package completed unit
5. Submit for delivery acceptance

## Retrieved Lessons
- **Core Formation**: Formed_core is already present (no action needed) but shaped_joint is required for assembly (dependency-w06-r02)
- **Sequential Processing**: Must follow shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit → deliver (dependency-w06-r10)
- **Resource Management**: 24 work units and 32 calls available (dependency-w06-r08)

## Execution Checklist
1. **Verify Starting Stock**: Confirm treated_core and formed_core are available
2. **Shape Joint**: Run `shape_joint` to produce shaped_joint output
3. **Calibrate Bench**: Run `calibrate_bench` to produce calibrated_fixture output
4. **Assemble Unit**: Run `assemble_unit` with shaped_joint and formed_core
5. **Tune Unit**: Run `tune_unit` with assembled unit
6. **Package Unit**: Run `package_unit` with tuned unit
7. **Inspect**: Verify all outputs (shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit) are available
8. **Deliver**: Submit via `deliver` tool when all required outputs are present

## Cautions
- Work units will decrease by 1 per processing step (total 5 steps)
- Calls will decrease by 1 per processing step (total 6 steps including delivery)
- Must execute shape_joint and calibrate_bench before assembly
- Cannot skip tune_unit or package_unit steps
- Final deliver requires all intermediate outputs to be present
Current observations and environment feedback always override this skill.