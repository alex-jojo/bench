workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Prerequisite Validation**: Before executing any processing tool, verify all required inputs are present in starting_stock or available_outputs. Do not reprocess outputs already available.
2. **Dependency Enforcement**: assemble_unit requires form_core, which requires treat_core; shape_joint must precede assemble_unit; calibrate_bench must precede tune_unit.
3. **Minimal Processing**: Apply tools directly to available inputs (starting_stock/available_outputs) without redundant calibration or preparatory steps.
4. **Submission Criteria**: Use finish_work_order for local/product targets after meeting all acceptance rules. Deliver only when all required outputs are present.
5. **Critical Step Integrity**: Ensure no processing steps are omitted; validate all prerequisite outputs exist before proceeding.

### Guardrails
- Check for existing outputs in starting_stock/available_outputs before processing.
- Do not assume starting_stock contains all required inputs; verify explicitly.
- Prioritize dependent steps (e.g., calibrate_bench → tune_unit, shape_joint → assemble_unit) to avoid missing prerequisites.

### Exception Handling
- If an output is missing, initiate the required processing step to generate it.
- If an output is redundant, skip processing and reuse the existing one.