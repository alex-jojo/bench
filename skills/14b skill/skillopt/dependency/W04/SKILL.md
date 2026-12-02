

## Core Workflow Principles

1. **Use the correct submission tool** based on task type:
   - `deliver` for delivery tasks requiring product acceptance
   - `finish_work_order` for local orders targeting specific outputs

2. **Perform only necessary processing steps**:
   - Reuse existing outputs from starting_stock
   - Avoid repeating completed operations
   - Follow acceptance rules for product/delivery orders

3. **Verify with inspect** when required outputs are not in starting_stock:
   - Check available_outputs and episode_completed_operations
   - Confirm prerequisites before executing new processing steps

## Prerequisite Verification
Always use the `inspect` tool before executing any processing step to confirm:
1. All required inputs are present in available_outputs
2. No missing prerequisites from starting_stock
3. Correct processing sequence for target deliverable

## Acceptance Rule Compliance
Only submit via finish_work_order or deliver when all outputs in the acceptance rule for the target are explicitly listed in available_outputs. Use inspect to verify this condition.

## Processing Order Rules
For any target output:
1. Identify all required processing steps from starting_stock and tool descriptions
2. Execute steps in dependency order (prerequisites first)
3. Use inspect after each step to validate progress toward target
