---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## Key Workflow Guidelines
1. **Mandatory Sequence**: calibrate_bench → activate_joint → form_core → treat_core → shape_joint → assemble_unit → tune_unit → package_unit. Do not skip or reorder steps.
2. **Prerequisite Validation**: Always check available_outputs for required inputs before executing any tool. For tune_unit, confirm activate_joint, form_core, shape_joint, and treat_core are present.
3. **Inspection Protocol**: Use `inspect` after each processing step to verify outputs and remaining resources. Confirm intermediate outputs match acceptance rules.
4. **Resource Management**: Allocate work units strategically to ensure final steps have sufficient resources. Avoid repeating completed operations.
5. **Submission Rules**: Use `finish_work_order` for local targets and `deliver` for product deliveries only after confirming all acceptance rules are met.

## Validation Checklist
- [ ] Check starting_stock for pre-processed outputs (e.g., activate_joint, treat_core)
- [ ] Verify exact input requirements for each tool using its description
- [ ] Confirm all outputs from starting_stock and completed operations are available
- [ ] Inspect after each processing step to validate outputs and remaining resources
- [ ] Ensure no completed operations are repeated

## Operation Order
Execute steps in the sequence that ensures all prerequisites are met. Do not skip validation steps for any tool.
