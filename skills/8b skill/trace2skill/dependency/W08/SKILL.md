---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow Steps
1. **Inspect starting_stock** to identify pre-existing outputs like treated_core and formed_core
2. **Verify prerequisites** for each tool using `inspect` before execution
3. **Track dependencies** systematically to ensure all required outputs are available
4. **Use available outputs** instead of reprocessing when possible

### Critical Inspection Checks
Always run `inspect` to confirm: 
- All tool prerequisites are met
- Starting stock components are utilized
- No missing dependencies exist before executing processing steps
- Outputs are not already present in starting_stock or available_outputs
- Minimal processing principle: Execute only operations required by the target's acceptance rule

### Submission Checklist
1. After each processing step, use `inspect` to verify all required outputs in the target's acceptance rule are present
2. Confirm the number of completed calls meets the task's minimum requirement
3. Only use `finish_work_order` for local targets; use `deliver` for product targets
4. Always cross-check submission tool requirements with the target's acceptance rules

### Mandatory Processing Chain
Form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → package_unit. Verify all outputs are completed before using deliver or finish_work_order. Confirm packaging-station output is present for product delivery.

### Starting Stock Verification
Always verify starting_stock first. Check if target outputs can be directly produced from pre-existing items (e.g., `output:activate_joint` in R01) and use finish_work_order when valid. For assembly, ensure `treat_core`, `form_core`, `activate_joint`, and `shape_joint` are completed. Prioritize operations with complete prerequisites and inspect available_outputs after each step. Monitor work units: each processing step consumes 1 unit, stop if below 1. Use direct tools for required outputs (e.g., `shape_joint` in R04) and submit immediately after successful production.
