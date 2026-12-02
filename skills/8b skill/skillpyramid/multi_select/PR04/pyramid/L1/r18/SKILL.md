---
name: multi-select-pr04-r18
description: |
  Supplier application review with entity identity verification
---

# Provisional Skill for Supplier Application Review

## Applicability Rules
- **Check A (Entity Identity)**  
  **Always applies** as a required precondition for all supplier applications.  
  *Delegated to atomic skill `check-entity-identity`.*

- **Check D (Platform Payment Authorization)**  
  **Applies if** `settlement_channel == "platform"`  

- **Check F (Onsite Staff Credentials)**  
  **Applies if** `onsite_service == true`  

## Procedure
1. **[reuse skill: check-entity-identity | when: Check A required | provides: Entity identity verification]**  
   - Always inspect Check A as a mandatory precondition.

2. Inspect applicable checks based on observed rules:  
   - Check D if `settlement_channel == "platform"`  
   - Check F if `onsite_service == true`  
   - Inspect other checks (B, C, E) if their conditions are determined by additional data.

3. **Submit report** with findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are "consistent"; otherwise, use `request_changes`.

4. **Reserve one call** for submission.  
   - Ensure no duplicate checks or evidence IDs are included.

## Notes
- **Shared operation**: Check A is now delegated to the atomic skill `check-entity-identity` as required by analysis.
- **Untested possibilities**:  
  - Check B may depend on `supplier_tier == "premium"`  
  - Check C and E are not required in this case due to lack of inspection.  
- **Limitations**:  
  - Single example cannot confirm "always" or "never" rules for checks B, C, and E.  
  - Further trajectories are needed to validate rules for these checks.
