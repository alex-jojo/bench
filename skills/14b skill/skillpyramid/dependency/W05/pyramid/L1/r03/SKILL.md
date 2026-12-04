---
name: dependency-w05-r03
description: |
  Direct Activation for Joint Output with Prerequisite Validation
---

# Direct Activation for Joint Output with Prerequisite Validation

## Purpose  
Execute the `activate_joint` tool to produce the `output:activate_joint` after validating prerequisites via a shared validation step.

## When to Use  
When the target is solely the activated joint output (`output:activate_joint`) and no prior processing (e.g., shaping or calibrating) is required. The trajectory confirms `activate_joint` can be executed directly from the initial stock, with prerequisite validation handled externally.

## Inputs / Expected Context  
- Starting stock with no prior processing  
- [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
- Confirmation that `activate_joint` is the sole target operation  

## Workflow  
1. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
2. Run the `activate_joint` tool to produce `output:activate_joint`  
3. Use the `inspect` tool to confirm the output is available in `available_outputs`  
4. Submit via `finish_work_order` once the target output is present  

## Verification  
- Confirm `output:activate_joint` is available via inspection after activation  
- Ensure no `missing_processing_prerequisite` errors are reported during validation  
- Verify submission succeeds only when the target output is present  

## Constraints / Guardrails  
- Repeating `activate_joint` scrapps the workpiece (per rules)  
- This rule does not establish `activate_joint` as universally sufficient for all joint-related targets (e.g., `output:assemble_unit`)  
- Prerequisite validation is now externally managed via the shared skill  

## Output  
- `output:activate_joint` confirmed as available in `available_outputs`
