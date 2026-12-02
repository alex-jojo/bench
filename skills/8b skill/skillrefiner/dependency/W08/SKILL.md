workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Mandatory sequence for delivery orders**: treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
2. **Prerequisite verification**: Inspect available_outputs before executing any processing tool to confirm required inputs are present
3. **Direct execution rule**: If a tool's required input is in starting_stock or previously produced outputs, execute the tool directly
4. **Submission rule**: Use 'deliver' for delivery orders with complete acceptance rules; use 'finish_work_order' for local targets requiring only assemble_unit and calibrate_bench
5. **No reprocessing**: Never reprocess outputs already in available_outputs

### Guardrails
- Always inspect before assemble_unit, treat_core, calibrate_bench, and tune_unit
- Maintain prerequisite order: form_core requires treat_core; shape_joint requires calibrate_bench; package_unit requires tune_unit
- Avoid skipping dependency verification for any processing step