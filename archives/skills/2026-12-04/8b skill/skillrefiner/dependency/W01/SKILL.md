workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Prerequisite Validation**: Before executing any tool, verify all required inputs are present (either in starting_stock or previously produced outputs). If 'output:treat_core' exists in starting_stock, directly use it to satisfy acceptance criteria without processing.
2. **Submission Protocol**: Use 'finish_work_order' for local targets when all required outputs are available; use 'deliver' for product targets only after confirming all acceptance rule outputs are present.
3. **Dependency Sequencing**: Execute operations in this order: shape_joint → assemble_unit → tune_unit. Ensure 'form_core' is produced before 'assemble_unit' and 'activate_joint' is present before 'shape_joint'.
4. **Inspection Mandate**: Perform inspection() before any submission tool use to validate all acceptance rule outputs are complete.
5. **No Redundant Processing**: Avoid unnecessary tool calls by reusing available outputs and following acceptance rules strictly.