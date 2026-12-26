---
name: dependency-r02-r08
description: |
  Expand period, store, and account groups in sequence to unlock source_rows for publication.
---

### Provisional Skill:  
**"Expand period, store, and account groups in sequence to unlock source_rows for publication."**  

### Observations:  
- **Applicability**: In trajectory R08, expanding `period_expanded`, `store_expanded`, and `account_expanded` (steps 1–3) enabled `source_rows` to become available in the worksheet. Publishing after these expansions succeeded without requiring additional tools like `map_lines` or `aggregate`.  
- **Evidence Rules Out**: The absence of `map_lines` or `aggregate` in the trajectory suggests these tools are not prerequisites for this specific deliverable (source_rows) in this context.  
- **Untested Possibility**: Other workflows might require `map_lines` or `aggregate` if source_rows depend on mapping or aggregation steps. However, this trajectory demonstrates that expanding groups directly unlocks the required output.  
- **Alternative Explanations**: The availability of `source_rows` could depend on pre-existing data in the base worksheet or the supplier’s batch, not explicitly on the expansions.  

### Notes:  
This skill is context-specific to the deliverable "source_rows" and the starting_stock provided. It does not generalize to all cases, as other workflows may require additional tools or steps.

# Expand Groups to Unlock Source Rows

## Purpose
Expand period, store, and account groups sequentially to unlock `source_rows` for publication by leveraging the reusable `expand-group-to-expanded-output` skill.

## When to Use
- The deliverable explicitly requires `source_rows` derived from expanded group outputs.
- The worksheet contains the base batch (`starting_stock`).
- No additional preprocessing (e.g., mapping, indexing) is required for the deliverable.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- Sufficient work units to execute three `expand_*` operations and `publish`.

## Workflow
1. **Expand Period**: [reuse skill: expand-group-to-expanded-output | when: expand period | provides: period_expanded]  
2. **Expand Store**: [reuse skill: expand-group-to-expanded-output | when: expand store | provides: store_expanded]  
3. **Expand Account**: [reuse skill: expand-group-to-expanded-output | when: expand account | provides: account_expanded]  
4. **Publish**: Call `publish` to submit the worksheet as the deliverable, as no further processing is required.

## Verification
- Confirm `period_expanded`, `store_expanded`, and `account_expanded` are present in the worksheet after the three expansions.  
- Ensure `publish` is called successfully without voiding the candidate.

## Constraints / Guardrails
- **Sequential Expansion**: Requires expanding all three groups (period, store, account) in sequence.  
- **No Preprocessing**: Assumes the base worksheet is preloaded and no additional steps (e.g., `load_dictionary`, `map_lines`) are required.  
- **Irreversible Failure**: If any expansion fails, the candidate is voided, and the task ends.

## Output
The worksheet containing `source_rows` unlocked through sequential group expansions, published as the deliverable.
