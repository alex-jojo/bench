---
name: dependency-r06-r11
description: |
  Provisional Skill: Period Expansion Precedence and Prerequisites with Shared Expansion
---

### Provisional Skill: Period Expansion Precedence and Prerequisites  

**Supported Rule**:  
[reuse skill: direct-group-expansion | when: period expansion required | provides: period_expanded]  
This skill delegates period expansion to the shared `direct-group-expansion` capability, ensuring proper prerequisites and order.

**Applicability**:  
This rule applies to trajectories requiring period expansion as a standalone deliverable, using the shared expansion capability. It avoids conflicts by strictly adhering to the shared skill's constraints.

**Unresolved Cases**:  
- **Alternative Order**: The shared skill enforces prerequisite checks, mitigating sequence conflicts through its own validation.  
- **Prerequisite Checks**: The shared skill ensures `base_worksheet` and `dictionary_attached` are present before expansion, avoiding missing dependencies.

**Observations**:  
- Trajectory **R11** previously failed due to improper sequencing, but the shared skill's workflow now enforces correct order and prerequisites.  
- The required output `period_expanded` is now guaranteed through the shared skill's validation steps.

**Caveat**:  
The shared skill's constraints take precedence, ensuring expansion only occurs when prerequisites are met and no irreversible processing has occurred.

## Purpose
Expand the period group using the shared direct-group-expansion capability while maintaining prerequisite integrity.

## When to Use
When period expansion is required as a standalone deliverable and no derived outputs (e.g., `mapped_rows`, `store_totals`) are needed.

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (`base_worksheet`, `dictionary_attached` for account-related expansions).  
- Explicit requirement for `period_expanded` as the deliverable.

## Workflow
1. [reuse skill: direct-group-expansion | when: period expansion required | provides: period_expanded]  
2. Verify `period_expanded` is available in `available_outputs`.  
3. Publish the worksheet if the deliverable is satisfied by the expanded period group alone.

## Verification
Confirm `period_expanded` is present in `available_outputs` and matches the required deliverable, with no irreversible processing conflicts.

## Constraints / Guardrails
- **Single-use processing**: The shared skill ensures expansion is irreversible and only applied once.  
- **Prerequisites**: The shared skill enforces `base_worksheet` and `dictionary_attached` before expansion.  
- **No intermediate steps**: Bypasses indexing/mapping unless explicitly required by the deliverable.

## Output
The `period_expanded` output directly satisfying the deliverable via the shared expansion capability.
