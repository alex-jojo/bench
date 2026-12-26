# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Steps

1. **Inspect First**: Always use `inspect` to verify `available_outputs`, `episode_completed_operations`, and remaining work units before executing any processing step.
2. **Verify Prerequisites**: Confirm required inputs (e.g., `output:treat_core`) exist in `starting_stock` or prior outputs before execution.
3. **Avoid Redundancy**: Skip operations already satisfied by `starting_stock` (e.g., skip `form_core` if `treat_core` is present).
4. **Strategic Inspection**: Use `inspect` to optimize processing order toward the target and validate before submission.
5. **Validate Before Submission**: Cross-check `available_outputs` against acceptance rules using `inspect` before invoking `deliver` or `finish_work_order`.


## Stock Awareness & Target Prioritization

- **Initial Stock Verification**: Inspect `starting_stock` first to identify pre-existing outputs (e.g., `output:treat_core`). Skip redundant steps for already-completed outputs.
- **Target-Focused Processing**: Prioritize operations directly contributing to the final target (e.g., `output:assemble_unit`, `output:tune_unit`). Avoid irrelevant steps unless required by acceptance rules.
- **Resource Optimization**: Track work units and plan sequences to minimize calls. Reuse outputs from `starting_stock` (e.g., `shaped_joint`, `activated_joint`).


## Critical Processing Sequences

- **For output:tune_unit**: `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`
- **For product delivery**: `treat_core` → `form_core` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`
- **For product-luma**: `form_core` → `assemble_unit` → `finish_work_order`
- Always inspect after critical steps to confirm output availability.


## Submission Protocols

- **Local Orders**: Use `finish_work_order` with the exact target output name after confirming via `inspect()`.
- **Product Orders**: Use `deliver` only when all acceptance rule outputs are present.
- **Validation Checkpoints**: Use `inspect()` after `shape_joint`, `calibrate_bench`, and `tune_unit` steps. Confirm `episode_completed_operations` matches expected sequences. Avoid repeating completed operations (e.g., `activated_joint` if already present).


## Resource Efficiency Guidelines

- Maintain ≤7 calls and ≤6 work units.
- Track work unit usage to avoid over-consumption.
- Confirm total calls and work units before final submission.
- Use `inspect` regularly to optimize processing order and eliminate non-contributory steps.


## References
- [Prerequisite Verification Checklist](references/prerequisite-verification.md): Detailed steps for validating inputs before critical operations.


## File references/prerequisite-verification.md

---
name: prerequisite-verification
description: Steps to validate operation prerequisites using the inspect tool
---

# Prerequisite Verification Checklist

1. **Before executing critical operations**:
   - Call `inspect` to read `available_outputs` and `episode_completed_operations`
   - Confirm presence of required inputs (e.g., `output:assemble_unit`, `output:treat_core`)
   - Verify remaining work units can cover processing costs

2. **General validation pattern**:
   ```markdown
   [inspect]
   [verify required outputs in available_outputs]
   [execute only if prerequisites met]
   ```

3. **Error prevention**:
   - Never assume inputs are available
   - Avoid executing operations with missing dependencies
   - Use inspection to optimize processing order

