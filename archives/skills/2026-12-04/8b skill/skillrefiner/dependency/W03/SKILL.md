workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core rules
1. **Direct execution rule**: If required_output's prerequisite is in starting_stock or previously produced, execute the corresponding tool directly after inspecting available_outputs
2. **Joint sequence rule**: activate_joint must precede shape_joint, which must both be available before assemble_unit
3. **Core formation rule**: If output:treat_core is present in starting_stock or previously produced, execute form_core directly after inspecting available_outputs
4. **Completion verification rule**: Before deliver or finish_work_order, explicitly verify all target-specific outputs (including package_unit) are available via inspect
5. **Dependency guardrail**: Use inspect tool before any processing step with known dependencies to verify all required outputs are available

### Exception handling
- If form_core can be executed directly via treat_core, skip calibrate_bench and assemble_unit
- Always confirm assemble_unit prerequisites (activate_joint + shape_joint) before execution
- Never submit without verifying all product-solis acceptance criteria