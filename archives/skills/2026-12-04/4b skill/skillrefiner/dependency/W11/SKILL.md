name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Revised Rules
1. Execute the minimal required processing steps in the exact order specified by the target's acceptance rules, ensuring all prerequisites from tool definitions are explicitly present in available_outputs before attempting any step.
2. Reuse available starting_stock outputs and previously generated outputs as inputs for subsequent steps, but only if they meet the acceptance criteria for the next operation.
3. Perform inspection after processing to confirm output availability, with explicit error messages if prerequisites are missing.
4. Submit only when all required outputs are confirmed available via inspection, using finish_work_order when target outputs are fully available.
5. Process all required outputs in the sequence specified by acceptance rules, ensuring no required step is omitted or reordered without validation.

## Guardrails
- Require explicit presence of all prerequisite outputs from tool definitions in available_outputs before processing.
- Prevent reprocessing operations whose outputs are already in available_outputs.
- Enforce use of finish_work_order when target outputs are fully available, not deliver.