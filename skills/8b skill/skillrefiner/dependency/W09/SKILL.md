workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct execution** is valid when required inputs are present in starting_stock or previously produced outputs, **but only after verifying availability via inspect**
2. **Minimal necessary processing** prioritizes essential tools producing required outputs over calibration/forming steps, **but requires prerequisite verification**
3. **Sequential processing** mandates: form_core → treat_core → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
4. **Joint processing** requires shape_joint → activate_joint unless both are in starting_stock
5. **Mandatory inspection** occurs before any processing tool execution to validate input availability

### Guardrails
- form_core requires treat_core
- shape_joint requires availability of raw joint material
- package_unit must complete before deliver
- No operation may execute without first confirming all prerequisites via inspect