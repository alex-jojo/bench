workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Prerequisite Validation**: Before initiating any processing step, explicitly verify all required inputs are available via inspection. (Prevents Cluster 101/100 failures)
2. **Critical Dependency Chain**: Execute calibrate_bench → tune_unit in sequence; form_core → treat_core → assemble_unit must be completed before packaging. (Enforces Cluster 0's critical dependencies)
3. **Conditional Joint Processing**: If output:activate_joint is present, shape_joint can be executed directly. However, if product-vela submission is required, calibrate_bench must precede shape_joint. (Balances Cluster 2's efficiency with Cluster 100's failure patterns)
4. **Complete Acceptance Requirements**: All outputs in the target's acceptance rule must be confirmed via inspection before deliver/finish_work_order. (Resolves Cluster 102's incomplete dependencies)
5. **Avoid Redundant Processing**: If an output exists in starting_stock or available_outputs, skip reprocessing unless explicitly required by an acceptance rule. (Optimizes Cluster 1's efficiency)

### Guardrails
- **No Assumed Independence**: No tool can be executed without first validating its prerequisites through inspection.
- **No Partial Submissions**: Delivery/submission is only permitted after full verification of all target-specific acceptance rules.