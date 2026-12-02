workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Sequential Processing Chain**: Execute form_core → treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → calibrate_bench → package_unit → deliver
2. **Direct Tool Usage**: If target output matches a tool's produced output and all required inputs are available in starting_stock or previously produced outputs, apply the tool directly followed by immediate submission using 'finish_work_order' without intermediate steps
3. **Prerequisite Validation**: Inspect() before any processing step not in starting_stock to verify all prerequisite outputs are available
4. **Critical Dependencies**: Calibrate_bench and form_core outputs are mandatory prerequisites for assemble_unit
5. **Local Target Submission**: Use finish_work_order for local targets only when all acceptance rule outputs are present

### Guardrails
- Never skip calibration steps when assembling units
- Always validate full dependency chains before processing
- Reuse starting_stock outputs to avoid redundant processing
- Fail fast with inspection() before critical operations