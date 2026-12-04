# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Follow these principles:
1. Inspect starting stock first to identify only missing prerequisites
2. Process operations in dependency-ordered sequences to avoid bottlenecks
3. Verify all required outputs via inspection before final submission
4. Follow the public task/tool interface for the current work order


## Verification via Inspection
After completing a processing step, use the inspect tool to confirm output availability and compliance with the target. This prevents submission errors and ensures all prerequisites are met before proceeding.

## Resource Efficiency
Complete the task in the fewest possible steps by avoiding redundant operations. Only perform operations strictly necessary to meet the target, as demonstrated by successful minimal-step workflows in recorded instances.

## Target-Driven Processing
Prioritize processing the exact output required by the target. When the target specifies a single required output (e.g., output:treat_core), directly process that output without unnecessary intermediate steps. This avoids wasting work units on irrelevant operations.


## Critical Workflow Rules
1. **Validate prerequisites**: Use `inspect` before executing critical steps (e.g., `form_core`, `treat_core`) to confirm all inputs are present in available_outputs.
2. **Target focus**: Only execute operations explicitly required for the final output (e.g., skip `shape_joint` if `output:activate_joint` is already present).
3. **Dependency inference**: After each step, use `inspect` to verify episode_completed_operations align with the target's acceptance rules.

## Operational Checkpoints

1. **Prerequisite Filtering**
   - Use `inspect` to identify outputs already present in starting_stock
   - Only process outputs not already available
   - Avoid redundant operations that would scrap the workpiece

2. **Dependency Sequencing**
   - Process `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` to satisfy acceptance rules
   - Ensure all upstream outputs are available before downstream operations

3. **Completion Verification**
   - Use `inspect` to confirm all required outputs are present
   - Check `episode_completed_operations` against target acceptance rules
   - Only use `deliver` when all product requirements are satisfied

4. **Resource Optimization**
   - Skip redundant steps by reusing pre-existing outputs (e.g., `output:activate_joint`, `output:treat_core`) from starting_stock
   - Plan steps to meet minimum_total_calls (8) and work unit targets through dependency analysis

5. **Submission Protocol**
   - Before using `deliver`, confirm all required outputs (e.g., `package_unit`, intermediate steps) are completed via inspection
   - Validate against product acceptance rules to avoid submission failures

- [dependency checks](references/dependency-checks.md)


## File references/dependency-checks.md

---
name: dependency-checks
description: Patterns for validating processing prerequisites
---

# Dependency Validation Patterns

## Prerequisite Verification Checklist
Before executing any processing step:
1. Run `inspect` to read available_outputs and episode_completed_operations
2. Cross-reference required inputs for the target operation (e.g., `form_core` requires `output:calibrate_bench` if not in starting_stock)
3. Confirm all dependencies are present in available_outputs or starting_stock
4. Avoid operations not explicitly required by the target output's acceptance rules

## Example: Form Core Validation
For `form_core`:
- Required input: `output:calibrate_bench` (if not in starting_stock)
- Validation sequence:
  1. `inspect` → check if `output:calibrate_bench` exists
  2. If missing, execute `calibrate_bench` first
  3. Re-inspect to confirm readiness for `form_core`

## Example: Joint Processing Validation
For `shape_joint`:
- Required input: `output:activate_joint`
- Validation sequence:
  1. `inspect` → confirm `output:activate_joint` is present
  2. If missing, execute `activate_joint` first
  3. Re-inspect to confirm readiness for `shape_joint`

## Target Alignment
- Map target requirements to required operations (e.g., `output:shape_joint` → `activate_joint` → `shape_joint`)
- Skip operations not in this chain (e.g., avoid `form_core` if `output:treat_core` is already present)

