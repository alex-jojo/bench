---
name: dependency-r11-r13
description: |
  Provisional Skill: Period Expansion Requires Group Hierarchy Validation
---

### Provisional Skill: Period Expansion Requires Group Hierarchy Validation  
**Supported Rule**: Expanding a period group requires verifying it is the outermost remaining group and that prerequisite expansions (e.g., account or store) are completed.  
**Applicability**: This rule applies when the worksheet contains an expanded account group but no exposed period group, and the period expansion step results in a candidate void.  
**Unresolved Case**: The trajectory (R13) shows that attempting `expand_period` after `expand_account` failed, suggesting the period group was not yet accessible. This does not confirm a universal "never" rule but highlights a potential dependency on group hierarchy or missing prerequisites.  
**Evidence**: Trajectory R13's failure to expand the period group after account expansion rules out direct period expansion without prior checks. Alternative explanations (e.g., insufficient work units, missing dictionary attachment) are not ruled out but are not tested here.  
**Caveat**: A single failure does not establish an always-void condition; further testing with different prerequisites or group states is required.

## Purpose
Expand the period group while validating group hierarchy and prerequisite expansions, using the shared `direct-group-expansion` skill for the core operation.

## When to Use
When the target deliverable requires period expansion after prerequisite group expansions (e.g., account or store), and the period group must be confirmed as the outermost remaining group.

## Inputs / Expected Context
- A worksheet containing an expanded account group but no exposed period group.
- A deliverable requiring period expansion as the final output.
- No missing dictionary attachment or line mapping, unless explicitly required by the deliverable.

## Workflow
1. **Validate Prerequisites**: Confirm the worksheet contains an expanded account group and no exposed period group.  
2. **Reuse Direct Expansion**: [reuse skill: direct-group-expansion | when: period group expansion required | provides: period_expanded]  
3. **Verify Group Hierarchy**: Ensure the period group is the outermost remaining group after expansion.  
4. **Publish**: If the period expansion matches the deliverable, publish the worksheet to complete the task.

## Verification
- Check that the worksheet contains `period_expanded` after successful expansion.  
- Confirm no intermediate steps (e.g., `map_lines`, `aggregate`) were performed.  
- Validate the period group is the outermost remaining group as required by the shared skill.

## Constraints / Guardrails
- **Prerequisite Dependency**: Requires an expanded account group before attempting period expansion.  
- **Group Hierarchy**: The period group must be the outermost remaining group; otherwise, expansion fails.  
- **No Overriding Logic**: This skill does not handle conflicts between group expansion order or downstream processing.  

## Output
The `period_expanded` output directly satisfying the deliverable, ready for publication.
