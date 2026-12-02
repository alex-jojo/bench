# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce and deliver a qualified product by applying core formation, joint shaping, calibration, assembly, treatment, packaging, tuning, and final delivery in a defined order while monitoring resource constraints.

## Possible Strategies
1. Start with inspecting starting_stock for pre-supplied `treat_core` and `activate_joint`
2. Execute core formation (`form_core`) and joint shaping (`shape_joint`)
3. Calibrate bench (`calibrate_bench`) before tuning (`tune_unit`)
4. Assemble unit (`assemble_unit`) with treated core and activated joint
5. Package completed unit (`package_unit`) before delivery
6. Monitor work units and remaining calls to avoid resource exhaustion

## Retrieved Lessons
- **Direct Tool Application**: Use `treat_core` and `activate_joint` directly from starting_stock (no processing needed)
- **Sequential Dependencies**: 
  - `form_core` → `shape_joint` → `assemble_unit` 
  - `calibrate_bench` → `tune_unit` 
  - `assemble_unit` → `package_unit` → `deliver`
- **Resource Management**: 
  - 24 work units available (sufficient for 7 core operations)
  - 32 remaining calls (enough for full sequence with inspections)

## Execution Checklist
1. **Inspect** starting_stock to confirm `treat_core` and `activate_joint` are available
2. **Apply `form_core`** (input: none, produces: `output:form_core`)
3. **Apply `shape_joint`** (input: none, produces: `output:shape_joint`)
4. **Calibrate bench** (input: none, produces: `output:calibrate_bench`)
5. **Assemble unit** (inputs: `form_core`, `shape_joint`, produces: `output:assemble_unit`)
6. **Tune unit** (inputs: `assemble_unit`, `calibrate_bench`, produces: `output:tune_unit`)
7. **Package unit** (input: `assemble_unit`, produces: `output:package_unit`)
8. **Deliver** (input: `package_unit`, produces: `output:delivered`)

## Cautions
- **Prerequisite Checks**: Verify all inputs are in `available_outputs` before executing dependent tools
- **Resource Limits**: 
  - 24 work units available for 7 core operations (24/7 = ~3.4 units per step)
  - 32 calls available for 8 steps (32/8 = 4 calls per step)
- **Single-Use Constraints**: Repeating any operation after success scraps the workpiece
- **Submission Requirement**: Must package before delivering (no direct assembly-to-deliver path)

Current observations and environment feedback always override this skill.