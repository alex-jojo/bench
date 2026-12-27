---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Prerequisite Checks
Before running any processing step, verify all required inputs are available using `inspect`. For package_unit, ensure treated_core, activated_joint, and shaped_joint are present. Check starting_stock for direct matches to target outputs.

### Critical Path
Follow the sequence: calibrate_bench → activate_joint → form_core → treat_core → shape_joint → assemble_unit → package_unit. Do not skip required steps like shape_joint when they are prerequisites for assembly.

### Tool Execution Order
Execute in this order: calibrate_bench (if not in starting_stock) → activate_joint → form_core → treat_core → shape_joint → assemble_unit → package_unit → finish_work_order. Use inspect after each step to validate outputs.

### Acceptance Criteria Verification
Check target's acceptance rules before submission. Ensure all required outputs (e.g., package_unit) are present. Wait for inspection results to confirm processing completion.

### Validation Checklist
- Always check available_outputs against target's acceptance rules
- Confirm all required outputs are present before submitting
- Do not submit until all prerequisite operations are confirmed
- Monitor available_outputs regularly
- Use "finish_work_order" when target is met
- Check starting_stock for pre-existing outputs (calibrate_bench, form_core, treat_core) and reuse them


### Inspection Requirements
Inspect after each processing step to confirm outputs match acceptance rules. Use inspect to verify available_outputs and operations since this work order began.

### Direct Submission Logic
If the output meets the work order's target acceptance criteria, submit using finish_work_order immediately. Direct production of required outputs (e.g., treat_core) qualifies for submission without further processing.

### Step Sequence Enforcement
DO NOT skip or reorder operations. Verify target output requirements and starting stock state before processing. Reuse starting_stock outputs when possible.


### Minimal Call Usage
Infer the processing sequence with minimum_total_calls=5. Use exactly 4 work units (1 per operation) to complete required steps.
