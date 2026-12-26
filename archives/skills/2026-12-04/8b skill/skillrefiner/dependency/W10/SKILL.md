workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct Use Rule**: Check starting_stock first; use finish_work_order if target is directly achievable without intermediate steps.
2. **Tool Execution Rule**: Execute tools immediately when inputs are available in starting_stock or available_outputs.
3. **Dependency Verification Rule**: Before executing any tool, inspect available_outputs to confirm all prerequisite inputs (including calibration/treatment steps) are present.
4. **Sequence Rule**: Execute form_core before assemble_unit, calibrate_bench before tune_unit, and package_unit before deliver. Ensure all acceptance rule outputs are available via inspect() before submission.
5. **Guardrail Rule**: If a tool's output matches the acceptance rule, execute it directly before submission after verifying all dependencies.

### Exception Handling
- **Calibration Guardrail**: Calibrate_bench requires explicit prerequisite verification via inspect() before execution.
- **Submission Guardrail**: Deliver/package_unit only after inspect() confirms all required outputs (tune_unit, package_unit) are present.
- **Dependency Override**: If starting_stock lacks required inputs, execute treatment/activation steps (treat_core, activate_joint) before proceeding.