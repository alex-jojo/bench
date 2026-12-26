# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
- [Prerequisite Checklist](references/prerequisite-checklist.md): Step-by-step guide to verifying processing prerequisites
- [Workflow Patterns](references/workflow-patterns.md): Dependency checklists for common deliverables


## Submission Protocols
- Use `finish_work_order` for local targets or product acceptance when all required outputs are confirmed.
- Use `deliver` only after all delivery acceptance outputs are present in `available_outputs` and the sequence is validated.
- Always inspect `available_outputs` and `episode_completed_operations` before submission to ensure compliance with acceptance rules.


## Example Processing Sequences
- **Product Assembly**: `tune_unit` → `treat_core` → `form_core` → `assemble_unit` (Patch 2)
- **Delivery Workflow**: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` (Patch 3)
- **Alternate Sequence**: `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit` → `deliver` (Patch 4)


## Processing Sequence
Follow this recommended order: `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`. This sequence ensures all required outputs are generated systematically. Alternative sequences may apply based on deliverable requirements (see Example Processing Sequences below).


## Execution Workflow
1. **Identify dependencies**: Analyze the target output (e.g., `output:calibrate_bench`) and determine required prerequisites from historical trajectories.
2. **Sequence operations**: Execute dependent steps in order (e.g., `activate_joint` → `shape_joint` → `calibrate_bench`), confirming each output via `inspect`.
3. **Verify completion**: Ensure all required outputs are available in `available_outputs` before using `finish_work_order` or `deliver` for submission.


## Critical Workflow Steps

### Prerequisite Verification
Always use the `inspect` tool to confirm all input requirements for a processing step before execution. This prevents irreversible failures from missing dependencies (e.g., `tune_unit` requires `assemble_unit` and `shape_joint` outputs).

### Target-Specific Processing
Identify the minimal path to the target output. For example, if the target is `output:tune_unit`, only execute steps that directly contribute to this goal (e.g., `assemble_unit`, `shape_joint`, `tune_unit`). Avoid steps like `treat_core` or `form_core` unless required by the target's acceptance rules.

### Resource Efficiency
Use `inspect` after each critical step to validate progress and avoid redundant calls. This saves work units and prevents confusion from unnecessary processing.


## Starting Stock Verification
Always inspect available_outputs for pre-existing components (e.g., activated joint, treated core) before initiating processing. Confirm these are present in starting_stock as defined by the current work order's rules.


## File references/prerequisite-checklist.md

---
name: prerequisite-checklist
description: Step-by-step guide to verifying processing prerequisites
---

# Prerequisite Verification Checklist

1. **Inspect Before Processing**  
   Use `inspect` to read `available_outputs` and `episode_completed_operations` before executing any tool. Confirm all required inputs are present in `available_outputs`.

2. **Validate Tool Requirements**  
   Cross-reference the tool's required inputs (from its `produces` definition) with the current `available_outputs`. For example:
   - `tune_unit` requires `assemble_unit` and `shape_joint` outputs
   - `package_unit` requires `assemble_unit` and `treat_core` outputs

3. **Check Acceptance Rules**  
   For product/delivery orders, ensure all outputs in the target's acceptance rule are completed. Use `inspect` to verify this before submission.

4. **Avoid Redundant Steps**  
   If the target is `output:tune_unit`, skip steps like `form_core` or `treat_core` unless explicitly required by the acceptance rules.

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Dependency checklists for common deliverables
---

# Workflow Pattern Reference

## Package Unit Requirements
To execute `package_unit` successfully:
1. Complete `tune_unit` (required prerequisite)
2. Confirm via `inspect` that `output:tune_unit` exists
3. Ensure no missing dependencies reported in inspection

## Delivery Acceptance Requirements
For `deliver` submissions:
- All outputs in the product's acceptance rule must be present
- Use `inspect` to validate completeness before submission

## Redundant Processing Avoidance
Common unnecessary steps to skip:
- `activate_joint` (unless joint-activation is the target)
- `shape_joint` (unless joint-shaping is required)
- `calibrate_bench` (unless fixture calibration is explicitly needed)

