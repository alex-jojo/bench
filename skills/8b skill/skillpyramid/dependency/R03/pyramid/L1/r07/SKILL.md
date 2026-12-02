---
name: dependency-r03-r07
description: |
  Generate store_totals by reusing expand-account and executing required processing steps in sequence.
---

# Generate Store Totals

## Purpose
Produce the `store_totals` deliverable by reusing the `expand-account` operation and executing required processing steps in sequence.

## When to Use
Use this skill when the worksheet requires `store_totals` and the necessary expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are available from prior operations or starting_stock.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded`, `period_expanded`, and `store_expanded` outputs must be available (either from starting_stock or prior operations).
- The `dictionary_attached` output must be present to support mapping.

## Workflow
1. [reuse skill: expand-account | when: expand account group | provides: account_expanded]
2. Apply `index_accounts` (produces `account_index`)  
3. Apply `map_lines` (produces `mapped_rows`)  
4. Apply `aggregate` (produces `store_totals`)  
5. Use `publish` to submit the final output.

## Verification
Confirm `store_totals` is present in `available_outputs` after execution. Validate that all intermediate outputs (`account_index`, `mapped_rows`) are correctly generated.

## Constraints / Guardrails
- This skill assumes `account_expanded`, `period_expanded`, and `store_expanded` are already available. Missing prerequisites will void the candidate.
- The `expand-account` reuse is mandatory for this workflow; omitting it disrupts the required dependency chain.
- Operations like `load_dictionary` or `inspect` are unnecessary due to pre-attached dictionary and validated starting_stock.

## Output
The `store_totals` deliverable, ready for publication.
