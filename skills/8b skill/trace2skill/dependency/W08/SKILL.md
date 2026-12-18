---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Dependency Validation
Before executing any tool, cross-check its acceptance rule requirements against available_outputs and starting_stock. Validate full prerequisite chains for critical tools (e.g., `tune_unit` requires `calibrate_bench` and `assemble_unit`). Maintain an explicit dependency map documenting which tools produce required inputs. Prioritize core paths like `calibrate_bench → assemble_unit → tune_unit` before final processing.

### Sequential Workflow
Process in execution order: `form_core → treat_core → assemble_unit → tune_unit → package_unit`. Always use `inspect` to verify available_outputs before processing. Packaging requires `output:tune_unit` as a prerequisite. Skip inspections when starting_stock contains all required inputs.

### Submission Requirements
Never submit until all target outputs are complete. Use `inspect` to confirm all operations in `episode_completed_operations` succeeded. Use `finish_work_order` for local targets, `deliver` for product/delivery orders. Validate submission tool compatibility with target requirements.

### Key Strategies
- **Direct Tool Application**: Use tools producing required outputs directly (e.g., `calibrate_bench` for `output:calibrate_bench`).
- **Input Verification**: Inspect starting_stock before processing.
- **Output Validation**: Check `available_outputs` before submission.
- **Immediate Submission**: Use `finish_work_order`/`deliver` instantly after target completion.

### Critical Practices
1. Verify starting_stock matches recorded experience
2. Track operations via `inspect` after each step
3. Validate output existence before dependent operations
4. Reuse pre-formed/treated cores and shaped/activated joints
5. Align step count with `minimum_total_calls` to avoid redundancy
