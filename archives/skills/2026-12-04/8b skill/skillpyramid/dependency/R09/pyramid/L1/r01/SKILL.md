---
name: dependency-r09-r01
description: |
  Direct Store Expansion using expand-group for store_expanded output
---

### Skill: Direct Store Expansion for Required Output  
**Rule**: [reuse skill: expand-group | when: store expansion | provides: group expansion]  
Delegate store expansion to the shared `expand-group` skill with the store parameter. This ensures atomic reuse of the group expansion pattern while maintaining task specificity for store-related workflows.  

**Applicability**: Valid when the target output is `store_expanded` and the worksheet contains the base batch (`base_worksheet`). Requires confirmation via `inspect` that `store_expanded` is not already present.  

**Unresolved Cases**:  
- **Alternative Paths**: If additional outputs like `mapped_rows` or `store_totals` are implicitly required, this trajectory would fail. However, the evidence here rules out such dependencies since publication succeeded without them.  
- **Voided Candidates**: If `expand_store` were already performed by the supplier, this step would void the candidate. The trajectory avoids this by ensuring `expand_store` is the first action through the shared skill's constraints.  

**Cited Evidence**:  
- **Trajectory R01**: Successfully achieved `store_expanded` via `expand-group` (store parameter) alone, published without further steps.  
- **Observation**: The `inspect` steps confirmed `store_expanded` was available post-expansion, validating its sufficiency for the task.  

**Note**: This rule does not preclude scenarios requiring additional expansions or mappings. It only establishes that `expand-group` is sufficient in this specific case for store expansion.

## Purpose
Perform direct store expansion by delegating to the shared `expand-group` skill with the store parameter.

## When to Use
When the required output is `store_expanded` and the worksheet contains the base batch (`base_worksheet`).

## Inputs / Expected Context
- `base_worksheet` containing the supplier's batch
- `inspect` confirmation that `store_expanded` is not already present

## Workflow
1. Confirm via `inspect` that `store_expanded` is not already available
2. Apply [reuse skill: expand-group | when: store expansion | provides: group expansion] to expand the store group
3. Verify that `store_expanded` is now available on the worksheet

## Verification
Check that `store_expanded` appears on the worksheet after execution.

## Constraints / Guardrails
- Only valid for store expansion tasks
- Requires `base_worksheet` to be present
- Cannot be used if `expand_store` was already performed by the supplier

## Output
`store_expanded` group output produced via the shared `expand-group` skill
