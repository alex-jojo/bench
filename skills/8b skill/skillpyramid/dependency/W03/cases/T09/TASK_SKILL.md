# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by executing core preparation, joint activation, assembly, tuning, packaging, and final delivery in required sequence.

## Possible Strategies
1. Execute core preparation: treat_core → form_core
2. Process joints: activate_joint → shape_joint
3. Assemble and tune unit: assemble_unit → tune_unit
4. Package final product: package_unit
5. Submit for delivery: deliver

## Retrieved Lessons
- **Core Treatment Dependency**: `form_core` requires `treat_core` (dependency-w03-r11)
- **Joint Activation Sequence**: `activate_joint` must precede `shape_joint` (dependency-w03-r08)
- **Assembly Prerequisites**: `assemble_unit` depends on completed joints and cores (dependency-w03-r10)
- **Packaging Requirement**: `package_unit` is mandatory for delivery acceptance (dependency-w03-r08)
- **Submission Rule**: Use `deliver` only after all intermediate outputs are available (dependency-w03-r08)

## Execution Checklist
1. **Core Preparation**:
   - Run `treat_core` (requires 1 work unit)
   - Run `form_core` (requires 1 work unit)

2. **Joint Processing**:
   - Run `activate_joint` (requires 1 work unit)
   - Run `shape_joint` (requires 1 work unit)

3. **Assembly & Tuning**:
   - Run `assemble_unit` (requires 1 work unit)
   - Run `tune_unit` (requires 1 work unit)

4. **Packaging**:
   - Run `package_unit` (requires 1 work unit)

5. **Delivery**:
   - Run `deliver` (no work units required)

## Cautions
- **Prerequisite Checks**: Verify all prior outputs exist before executing each step
- **Work Unit Limits**: 24 work units available - 6 steps × 1 work unit = 6 units used
- **Call Limits**: 32 calls available - 6 steps + 1 delivery = 7 calls used
- **Error Handling**: If any step fails, restart from the last successful operation
- **Submission Validity**: Confirm all required outputs are available before using `deliver`

Current observations and environment feedback always override this skill.