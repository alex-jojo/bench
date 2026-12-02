---
name: dependency-r08-r02
description: |
  Expand the account group using the reusable `expand-group` skill, then publish the worksheet if account_expanded is the required deliverable.
---

### Expand Account Group
**Purpose**  
Expand the account group using the reusable `expand-group` skill to produce `account_expanded`, then publish the worksheet if that output meets the deliverable requirements.

**When to Use**  
- When the required output is `account_expanded`.  
- When the worksheet lacks the `account_expanded` output and the account group is the outermost remaining group.  

**Inputs / Expected Context**  
- The worksheet must not already contain `account_expanded` in `available_outputs`.  
- The account group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Inspect Worksheet**: Use `inspect` to confirm `account_expanded` is not already available.  
2. **Expand Account Group**: [reuse skill: expand-group | when: group is account | provides: account_expanded]  
3. **Verify Availability**: Confirm `account_expanded` appears in `available_outputs` after expansion.  
4. **Publish**: If `account_expanded` is the required deliverable, use `publish` to submit the worksheet.  

**Verification**  
- Check that `account_expanded` is present in `available_outputs` after expansion.  
- Ensure no irreversible failures occur during expansion (e.g., expanding a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the account group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `account_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only triggers the reusable expansion.  

**Output**  
- The `account_expanded` output added to `available_outputs` if the deliverable requires it.
