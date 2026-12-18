---
name: dependency-r11-r08
description: |
  Expand account, store, and period groups using direct-group-expansion before publication
---

# Dependency R11-R08: Expand Groups Before Publication

## Purpose
Expand account, store, and period groups using the direct-group-expansion skill to prepare the worksheet for publication when the deliverable requires period, store, and source account details.

## When to Use
When the target deliverable explicitly requires period, store, and source account information, and the workflow necessitates expanding all three groups before publication.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring period, store, and source account details (e.g., `source_rows`).
- No prerequisites like `map_lines` or `aggregate`, as this skill focuses solely on group expansion.

## Workflow
1. **Expand Account Group**: [reuse skill: direct-group-expansion | when: expand account | provides: account_expanded]  
2. **Expand Store Group**: [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded]  
3. **Expand Period Group**: [reuse skill: direct-group-expansion | when: expand period | provides: period_expanded]  
4. **Publish**: Confirm all three expansions are complete and publish the worksheet.

## Verification
- Check that `account_expanded`, `store_expanded`, and `period_expanded` outputs exist on the worksheet.  
- Ensure no intermediate processing (e.g., `map_lines`, `aggregate`) was performed, as they are unnecessary for this workflow.  

## Constraints / Guardrails
- **Group-Specific Expansion**: Only expands account, store, and period groups; does not handle other group types.  
- **Order Flexibility**: While the original trajectory used account → store → period, independent expansions can be reordered as tools allow.  
- **No Prerequisite Skipping**: Missing any expansion (e.g., omitting `period_expanded`) will prevent successful publication.  

## Output
The worksheet with expanded account, store, and period groups, ready for publication when the deliverable matches the expanded group outputs.
