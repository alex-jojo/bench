---
name: tool-driven-output-generation
description: |
  High-level pattern of using processing tools in sequence to generate required outputs for work orders.
---

# Tool-Driven Output Generation for Work Orders

## Purpose
Provide a framework for applying processing tools in sequence to generate required outputs (e.g., store_expanded, account_index, mapped_rows) for work orders, ensuring dependencies are met and deliverables are validated.

## When to Use
When a work order requires generating structured outputs via tool application, even when outcomes (success/failure) vary.

## Inputs / Expected Context
- Available tools (e.g., `expand_store`, `index_accounts`, `map_lines`, `aggregate`).  
- Required outputs (e.g., `store_expanded`, `account_index`, `mapped_rows`, `store_totals`).  
- Starting stock (e.g., `base_worksheet`, `dictionary_attached`).  

## Workflow
1. **Identify required outputs** and their dependencies (e.g., `store_expanded` requires `expand_store`).  
2. **Apply tools in sequence** to generate outputs, ensuring prerequisites are met (e.g., `index_accounts` before `map_lines`).  
3. **Validate outputs** via `inspect` to confirm they meet deliverable criteria.  
4. **Publish** when all required outputs are present and no irreparable failures occurred.  

## Verification
- Check if required outputs (e.g., `store_expanded`, `mapped_rows`) are present in available outputs.  
- Confirm no irreversible failures (e.g., `candidate_void`) occurred during tool application.  
- Validate `publish` succeeded only after all dependencies are resolved.  

## Constraints / Guardrails
- Tools must be applied in valid sequences (e.g., `expand_store` before `expand_account`).  
- Irreversible failures (e.g., `candidate_void`) end the order immediately.  
- No tool can be reused once applied (single-use rule).  

## Output
Successful generation of required outputs and validation via `publish`, ensuring deliverables meet task criteria.
