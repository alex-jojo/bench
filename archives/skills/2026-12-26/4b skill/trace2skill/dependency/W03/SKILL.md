---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Verify prerequisites**: Use `inspect` to confirm available_outputs before executing any processing step. Check for required inputs explicitly via `inspect`.
2. **Track required outputs**: Maintain a list of outputs needed for the target and ensure each step contributes to achieving them.
3. **Follow dependency order**: Execute operations in a sequence respecting prerequisite relationships (e.g., `shape_joint` before `treat_core`).
4. **Avoid redundant steps**: Skip non-essential tools like `calibrate_bench` or `tune_unit` unless explicitly required by acceptance rules.
5. **Use inspection protocol**: Call `inspect` after critical steps (e.g., `form_core`, `treat_core`) to confirm outputs meet requirements before proceeding.
6. **Critical path workflow**: Complete `shape_joint` → `treat_core` → `form_core` → `assemble_unit` (adjust sequence based on acceptance rules).


### Validation Checkpoints
- Always inspect available_outputs before starting processing
- Verify prerequisites are present in starting_stock
- Confirm target output is explicitly defined in acceptance rules

### Direct Processing
- When target is clearly defined, execute the corresponding tool directly
- Avoid exploratory steps when target is unambiguous

### Submission Protocol
- Use "finish_work_order" for local/product targets
- Only submit when target output is fully available and validated


- Check starting stock for pre-processed outputs (e.g. treated_core, formed_core) to avoid redundant processing
- Execute operations in sequence: shape_joint → treat_core → form_core → assemble_unit. Use starting_stock outputs first. Inspect after each critical step.
- Avoid calibrate_bench unless explicitly required by acceptance rules
- Use only necessary tools to minimize work unit consumption


## Critical Path Workflow

1. shape_joint
2. treat_core
3. form_core
4. assemble_unit
(Adjust sequence based on acceptance rules)