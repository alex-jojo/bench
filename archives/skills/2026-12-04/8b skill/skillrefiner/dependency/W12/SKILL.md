workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Prerequisite validation** - Before executing any processing step, explicitly verify all required inputs are present in available_outputs (starting_stock or previously produced)
2. **Direct tool execution** - When a tool's required inputs are confirmed available, apply the tool directly to produce its output without unnecessary intermediate steps
3. **Sequential execution** - For product_delivery_acceptance_rule, required outputs must include form_core, shape_joint, calibrate_bench, tune_unit, assemble_unit, and package_unit in any order, with deliver tool submission as final step
4. **Submission verification** - Before using deliver/finish_work_order, explicitly confirm all acceptance rule outputs are present in available_outputs
5. **Critical step validation** - For assemble_unit, tune_unit, and product delivery operations, validate all required inputs are completed before processing

### Guardrails
- Never assume intermediate outputs are available without explicit verification
- Always check starting_stock availability for critical inputs
- Never execute processing steps with missing prerequisites
- Never submit without confirming all required outputs are present

### Acceptance Rules
- product_delivery_acceptance_rule requires: [form_core, shape_joint, calibrate_bench, tune_unit, assemble_unit, package_unit]