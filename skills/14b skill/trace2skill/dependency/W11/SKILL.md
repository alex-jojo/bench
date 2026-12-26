# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference: Workflow Patterns
For detailed examples of processing sequences and edge cases, see [references/workflow-patterns.md](references/workflow-patterns.md).


## Validation Checkpoints
1. Before processing: inspect starting_stock and compare with target requirements
2. After each operation: verify new output appears in available_outputs
3. Before submission: confirm all delivery-qualified outputs are present and count total calls


## Minimal Processing Sequences
### General Path (when starting_stock is incomplete):
`form_core` → `treat_core` → `assemble_unit` → `shape_joint` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`

### Product-orion Shortcut (when `output:activate_joint` exists in starting_stock):
`shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order` (4 calls total)


## Dependency Validation Rules
- `output:assemble_unit` requires both `output:form_core` (via `form_core`) and `output:treat_core` (from starting_stock)
- `output:package_unit` depends on `output:assemble_unit` and `output:tune_unit`
- Always verify prerequisites exist in available_outputs before executing dependent operations


## Inspection-First Workflow
1. Always start with `inspect` to verify available_outputs and episode_completed_operations
2. Confirm starting_stock contents before processing to skip redundant steps (e.g., avoid `form_core` if `output:treat_core` exists)
3. Use `inspect` after critical steps (e.g., `form_core`, `assemble_unit`) to catch missing dependencies early


## File references/workflow-patterns.md

# Workflow Patterns
## General Sequence
form_core → treat_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver

## Product-orion Shortcut
shape_joint → calibrate_bench → tune_unit → finish_work_order

## Validation Rules
- Always check available_outputs after each step
- Count calls to ensure minimal execution
- Skip redundant steps if outputs exist in starting_stock

