---
name: multi-select-pr12-r14
description: |
  Provisional Skill: Supplier Application Review Rules
---

```markdown
# Provisional Skill: Supplier Application Review Rules

## Supported Applicability Rules
Each check's applicability is determined by the following rules, derived from trajectory R14 (steps 1-7):

### Check A: Entity identity
- **Applicable always** (reward 1 in R14).  
  *Evidence*: Always required, regardless of attributes.  
  *Unresolved*: No counterexamples in this trajectory.

### Check B: Account ownership
- **Applicable always** (reward 1 in R14).  
  *Evidence*: Always required, regardless of attributes.  
  *Unresolved*: No counterexamples in this trajectory.

### Check C: Direct settlement documents
- **Applicable only if** `settlement_region` is **domestic**.  
  *Evidence*: Reward 0 in R14 (overseas region, direct channel).  
  *Ruled out*: Not applicable for overseas settlements.  
  *Unresolved*: Could depend on additional attributes (e.g., `settlement_channel`).

### Check D: Platform payment authorization
- **Applicable only if** `settlement_channel` is **platform**.  
  *Evidence*: Reward 0 in R14 (direct channel).  
  *Ruled out*: Not applicable for direct settlements.  
  *Unresolved*: Could depend on `settlement_region`.

### Check E: Data processing terms
- **Applicable if** `data_access` is **personal**.  
  *Evidence*: Reward 1 in R14 (personal data access).  
  *Unresolved*: Could also depend on `supplier_tier` or `settlement_region`.

### Check F: Onsite staff credentials
- **Applicable if** `onsite_service` is **true**.  
  *Evidence*: Reward 1 in R14 (onsite service required).  
  *Unresolved*: Could depend on `supplier_tier`.

## Unresolved Cases
- **Check C**: Could depend on `settlement_channel` (direct vs. platform) in addition to `settlement_region`.  
- **Check D**: Could depend on `settlement_region` (domestic vs. overseas) in addition to `settlement_channel`.  
- **Check E**: Could require `supplier_tier` (premium vs. standard) in addition to `data_access`.  
- **Check A and B**: No evidence of dependency on attributes; may always apply.

## Procedure for Application
1. **Inspect checks based on attributes**:
   - Run checks A and B unconditionally.
   - Run check C if `settlement_region` is domestic.
   - Run check D if `settlement_channel` is platform.
   - Run check E if `data_access` is personal.
   - Run check F if `onsite_service` is true.
2. **Submit report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `request_changes` if any check has a defective finding (e.g., Check A's mismatch).
   - Complete all checks even if defects are found.

## Cited Observations
- **Check C inapplicability**: Trajectory R14, step 5 (reward 0 for overseas region).  
- **Check D inapplicability**: Trajectory R14, step 3 (reward 0 for direct channel).  
- **Check E applicability**: Trajectory R14, step 1 (reward 1 for personal data access).  
- **Check F applicability**: Trajectory R14, step 2 (reward 1 for onsite service).  
``` 

This skill preserves alternative explanations (e.g., potential dependencies on untested attributes) while distinguishing rules ruled out by evidence (e.g., Check C for overseas settlements).
