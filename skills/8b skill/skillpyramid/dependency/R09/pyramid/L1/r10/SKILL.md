---
name: dependency-r09-r10
description: |
  Generate mapped_rows by expanding required groups through the expand-group skill, loading the dictionary, and applying mapping logic.
---

# Dependency R09 R10

## Purpose
Generate mapped_rows by expanding necessary groups through the expand-group skill, loading the account dictionary, and applying mapping logic to source_rows.

## When to Use
When source_rows require group expansions (store, period, account) to become accessible for mapping, and the dictionary must be loaded to link accounts to supplier records.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and be in a state where group expansions are required to unlock source_rows.

## Workflow
1. [reuse skill: expand-group | when: expand period and account | provides: period_expanded, account_expanded]  
   Expand the period and account groups to unlock temporal and financial context for source rows.  
2. Load the account dictionary to establish mappings between accounts and supplier records.  
3. Apply `map_lines` to assign reporting lines to original postings using the now-accessible source_rows.  
4. Publish `mapped_rows` as the deliverable once all prerequisites are satisfied.

## Verification
Confirm `mapped_rows` appears in `available_outputs` after successful execution and all prerequisite expansions/dictionary loading are complete.

## Constraints / Guardrails
- Group expansions must occur in any order since they are independent.  
- Dictionary loading is mandatory for accurate mapping.  
- Reusing `expand-group` ensures atomic expansion operations are applied correctly.  
- This workflow assumes `source_rows` are not pre-supplied and require explicit expansion.  

## Output
The `mapped_rows` dataset with reporting lines assigned to original postings, ready for delivery.
