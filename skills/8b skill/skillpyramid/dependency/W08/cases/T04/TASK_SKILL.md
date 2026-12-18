# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing core and joint components, assembling, calibrating, tuning, packaging, and submitting via the delivery tool.

## Possible Strategies
1. **Core and Joint Preparation**: 
   - Process `treat_core` (required for `form_core`) 
   - Use pre-existing `activate_joint` to directly shape the joint
2. **Assembly and Refinement**: 
   - Assemble unit using formed core and shaped joint
   - Calibrate and tune the assembled unit
3. **Packaging and Delivery**: 
   - Package the refined unit
   - Submit via `deliver` tool

## Retrieved Lessons
- **Core Preparation**: `treat_core` must precede `form_core` (from dependency-w08-r18)
- **Joint Processing**: `shape_joint` can be applied directly to pre-existing `activate_joint` (from dependency-w08-r04)
- **Sequential Dependency**: All steps must follow the order in dependency-w08-r09 to meet delivery acceptance rules
- **Resource Management**: 8 processing steps consume 8 work units (leaving 16 remaining) within the 24-unit limit

## Execution Checklist
1. **Confirm Prerequisites**:
   - `inspect` to verify `output:activate_joint` is available (already present)
   - `treat_core` (1 work unit) → produces `output:treat_core`
   - `form_core` (1 work unit) → produces `output:form_core` (requires `output:treat_core`)
2. **Joint Processing**:
   - `shape_joint` (1 work unit) → produces `output:shape_joint` (uses pre-existing `output:activate_joint`)
3. **Assembly**:
   - `assemble_unit` (1 work unit) → produces `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`)
4. **Calibration**:
   - `calibrate_bench` (1 work unit) → produces `output:calibrate_bench`
5. **Tuning**:
   - `tune_unit` (1 work unit) → produces `output:tune_unit`
6. **Packaging**:
   - `package_unit` (1 work unit) → produces `output:package_unit`
7. **Final Submission**:
   - `deliver` (0 work units) → submit for delivery acceptance

## Cautions
- **Prerequisite Order**: Skipping `treat_core` or `form_core` will fail due to missing inputs
- **Resource Limits**: 8 work units will be consumed, leaving 16 remaining (within 24-unit limit)
- **Submission Tool**: Use `deliver` explicitly; `finish_work_order` may fail if outputs don't match delivery rules
- **Single-Use Constraint**: Repeating any step (e.g., re-shaping joint) will scrap the workpiece

Current observations and environment feedback always override this skill.