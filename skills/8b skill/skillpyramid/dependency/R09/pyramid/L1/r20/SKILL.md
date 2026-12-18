---
name: dependency-r09-r20
description: |
  Provisional Skill: "Load Dictionary, Expand Groups, Map Lines, and Aggregate for Deliverable"
---

# Provisional Skill: "Load Dictionary, Expand Groups, Map Lines, and Aggregate for Deliverable"

## Purpose
Structure raw data into mapped rows with period/store/account context and generate totals for deliverables.

## When to Use
When the deliverable requires mapping original postings to reporting lines with hierarchical context and optional aggregation.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and a dictionary for account mapping.

## Workflow
1. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
   Apply `expand_period` to unlock period hierarchy.  
2. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
   Apply `expand_account` to unlock account hierarchy.  
3. Use `load_dictionary` to attach the account dictionary for accurate mapping.  
4. Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
5. If totals are required, apply `aggregate` to generate store-level summaries.  

## Verification
Confirm `mapped_rows` is available after mapping. Check for `store_totals` if aggregation was performed.

## Constraints / Guardrails
- Group expansions must occur before mapping.  
- Aggregation is optional and requires valid `mapped_rows`.  
- Publication fails without complete `mapped_rows` or required totals.

## Output
Mapped data rows with period/store/account context (`mapped_rows`) and/or store-level totals (`store_totals`)
