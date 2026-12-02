---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify prerequisites before executing any tool operation. Use `inspect` to confirm all required inputs are available in available_outputs. Check tool requirements against their descriptions to ensure exact input dependencies. Process operations in dependency order, ensuring tools with multiple inputs are executed only after required outputs are generated.

### Prerequisite Check
Before attempting final steps, verify all required inputs (e.g., `output:activate_joint`, `output:shape_joint`, `output:treat_core`) are present in available_outputs. Use `inspect` to confirm outputs after each step.

### Tool Order Checklist
1. Calibrate bench
2. Form core
3. Treat core
4. Shape joint
5. Activate joint
6. Assemble unit
7. Tune unit
8. Package unit

Always use `inspect` after each step to track progress and confirm prerequisites.

### Processing Sequence
Check starting_stock for required outputs and reuse them if available. Follow the inferred processing sequence: form_core → assemble_unit → calibrate_bench → tune_unit → package_unit. Inspect available_outputs after each processing step to identify missing requirements.

### Validation Requirements
- Confirm all outputs in acceptance rules are present and valid
- Use `inspect` tool to verify available_outputs before submission

### Submission Criteria
Use `finish_work_order` when the workpiece meets the target requirements. Use `deliver` only when the product is ready for delivery acceptance. Avoid repeating completed operations. Check acceptance rules for product orders to ensure all required outputs are present before submission.

### Efficiency Guidelines
Always check if the target output is directly producible by a tool and use it immediately if so. Verify all required outputs are available via inspection before submission. Inspect the workpiece twice to confirm output availability before submission.
