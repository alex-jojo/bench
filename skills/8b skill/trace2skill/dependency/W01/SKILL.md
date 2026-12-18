---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Guidelines
1. **Verify prerequisites**: Confirm all tool inputs are in `available_outputs` via `inspect` before execution
2. **Prioritize core steps**: Complete `form_core` → `treat_core` before assembly operations
3. **Validate output compatibility**: Use treated_core from stock, not formed_core
4. **Mandatory inspections**: Call `inspect` after each step and before submission to validate dependencies
5. **Avoid non-essential steps**: Execute only operations required by the target's acceptance rule
6. **Validate tool order**: Ensure prerequisite outputs exist before invoking a tool

## Key Workflow Principles
1. **Direct Tool Mapping**: Identify and execute tools that directly produce required outputs to avoid redundant steps
2. **Starting Stock Inspection**: Always inspect starting_stock first to leverage pre-existing resources (e.g., treated_core, formed_core, activate_joint)
3. **Dependency Sequencing**: Follow verified processing order: `form_core` → `treat_core` → `shape_joint` → `activate_joint` → `assemble_unit` → `tune_unit` → `package_unit`
4. **Resource Verification**: Use `inspect` after each operation to confirm `available_outputs` and remaining resources. Cross-check outputs against acceptance rules before proceeding
5. **Submission Validation**: Submit only when all required outputs are available. Use `finish_work_order` for local targets and `deliver` for product delivery. Always verify acceptance criteria are met before final submission

## Error Prevention
⚠ **Do not submit without packaging** - `package_unit` is required for product delivery
⚠ **Monitor work units** - Track resource allocation during critical steps to avoid premature failure
⚠ **Validate sequence** - Follow core-forming → treatment → assembly → tuning → joint shaping → activation → packaging to prevent missing_processing_prerequisite errors
⚠ **Submit only after seven outputs** - Ensure all required outputs (treated_core, shaped_joint, assembled_unit, tuned_unit, packaged_unit, etc.) are available before final submission
