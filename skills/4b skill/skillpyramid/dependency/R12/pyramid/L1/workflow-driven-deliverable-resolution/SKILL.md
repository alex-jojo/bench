---
name: workflow-driven-deliverable-resolution
description: |
  A high-level skill guiding the structured application of tools to resolve deliverables through sequential processing and output generation.
---

# Workflow-Driven Deliverable Resolution  

## Purpose  
Provide a framework for resolving work orders by applying a sequence of tools to generate required outputs, which are then validated for publication.  

## When to Use  
When a work order requires structured output generation through stepwise processing, involving tool application, output generation, and deliverable validation.  

## Inputs / Expected Context  
- Available tools: expand_account, expand_store, expand_period, load_dictionary, map_lines, aggregate  
- Required outputs: account_expanded, store_expanded, period_expanded, dictionary_attached, mapped_rows, store_totals  
- Deliverable validation criteria (e.g., publication conditions)  

## Workflow  
1. **Tool Application**: Execute a sequence of tools (e.g., expand_account, load_dictionary) to generate required intermediate outputs.  
2. **Output Generation**: Ensure each tool produces its designated output (e.g., account_expanded, dictionary_attached).  
3. **Deliverable Validation**: Verify that the final output meets the deliverable criteria (e.g., store_totals, mapped_rows) before publication.  
4. **Publication**: Submit the worksheet for delivery when all prerequisites are satisfied and the deliverable is validated.  

## Verification  
- Confirm the presence of required outputs (e.g., dictionary_attached, store_totals) in available_outputs.  
- Validate that the deliverable meets the specified criteria (e.g., correct_submission, task_success).  

## Constraints / Guardrails  
- Tools must be applied in the correct sequence to avoid candidate voids or invalid outputs.  
- Reuse pre-existing outputs (e.g., source_rows) where applicable to minimize processing steps.  
- Publication is only valid when all deliverable criteria are met and no prerequisites are missing.  

## Output  
A structured workflow that resolves deliverables through sequential tool application, output generation, and validation, ensuring compliance with task requirements.
