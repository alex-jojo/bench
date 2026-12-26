workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct Execution Rule**: If required_output is in starting_stock or can be produced by a single tool execution, use that tool directly **after** verifying all prerequisites via `inspect`.
2. **Dependency Chain Rule**: Execute tools in strict input dependency order (e.g., `shape_joint` and `calibrate_bench` must complete before `assemble_unit`).
3. **Inspection Guardrail**: Run `inspect` before any processing tool to confirm all required inputs are available in `available_outputs`.
4. **Submission Rule**: Use `deliver` for product orders and `finish_work_order` for local orders **only after** `inspect` confirms full acceptance criteria are met.

### Exception Handling
- **Critical Prerequisite Check**: Explicitly verify `form_core` availability before `assemble_unit` (based on recurring failure patterns).
- **No Unnecessary Steps**: Avoid redundant operations like `calibrate_bench` if direct paths exist.