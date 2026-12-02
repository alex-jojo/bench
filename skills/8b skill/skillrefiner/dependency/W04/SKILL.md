workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Mandatory Sequence**: treat_core → form_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit
2. **Prerequisite Check**: Before executing any processing step, inspect available_outputs to verify all required inputs are present
3. **Direct Execution**: If output:treat_core exists in starting_stock, form_core can be executed directly without calibration steps
4. **Joint Dependency**: activate_joint must precede shape_joint; both are required for assemble_unit
5. **Final Validation**: Use inspect to confirm all target-specific acceptance rules are met before deliver/finish_work_order

### Guardrails
- Never assume starting_stock provides all prerequisites
- Always validate tool-specific input requirements
- Sequential processing must follow documented dependency chains
- Submission tools require explicit confirmation of complete output chain