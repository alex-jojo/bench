---
name: dependency-w02-r01
description: |
  Direct Treated Core Production with Sequential Validation
---

### Direct Treated Core Production with Sequential Validation  
**Supported Rule**: When the target output is `output:treat_core` and no prior processing steps are required, this skill delegates to sequential-prerequisite-validation to enforce dependency order before directly invoking `treat_core`.  

## Purpose
Produces `output:treat_core` directly when no prerequisites are needed, while enforcing sequential processing through prerequisite validation.  

## When to Use
For workflows requiring direct core treatment when starting_stock confirms no dependencies, with sequential validation as a guardrail.  

## Inputs / Expected Context
- Starting_stock explicitly stating no required processing operations  
- Acceptance rule requiring only `output:treat_core`  
- Access to `sequential-prerequisite-validation` for dependency enforcement  

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: no dependencies | provides: validated sequence]  
2. If validation succeeds and no prerequisites are required:  
   - Directly invoke `treat_core` to produce `output:treat_core`  
   - Confirm availability via inspection  
3. Use `finish_work_order` for submission when `output:treat_core` is complete  

## Verification
- Confirm prerequisite validation passed without errors  
- Ensure `output:treat_core` appears in available_outputs  
- Validate submission tool aligns with acceptance rules  

## Constraints / Guardrails
- **Mandatory Validation**: Cannot bypass sequential-prerequisite-validation  
- **No Hidden Dependencies**: Starting_stock must explicitly state no prerequisites  
- **Single Output**: Only valid for workflows requiring `output:treat_core` as the sole output  
- **Error Handling**: Fails if validation detects missing prerequisites  

## Output
`output:treat_core` produced directly after validated dependency sequence, ready for submission
