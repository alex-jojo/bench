---
name: dependency-r02-r02
description: |
  Provisional Skill: Store Expansion for Handoff using shared expansion capability
---

### Provisional Skill: Store Expansion for Handoff  
**Supported Rule:** To fulfill a "store_expanded" requirement, reuse the shared group expansion capability to expand the store group directly. This action produces the required output and enables publication.  
**Applicability:** Valid when the target deliverable explicitly requires "store_expanded" and no other grouping expansions (e.g., period or account) are needed.  

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- Sufficient work units to execute the `expand_store` tool and `publish`.

## Workflow
1. **Identify Group Type**: Determine that the deliverable requires "store_expanded".
2. **Execute Expansion**: [reuse skill: expand-group-to-expanded-output | when: store expansion needed | provides: store_expanded output]
3. **Publish**: The shared skill handles immediate publication as no further processing is required.

## Verification
- Confirm the `store_expanded` output is present in the worksheet after the shared skill is applied.
- Ensure publication succeeds without voiding the candidate.

## Constraints / Guardrails
- **Single Group Expansion**: Only store group expansion is supported via this skill.
- **No Preprocessing**: Assumes base worksheet is preloaded and no additional steps are required.
- **Irreversible Failure**: If the specified group is missing or the shared skill fails, the candidate is voided.
