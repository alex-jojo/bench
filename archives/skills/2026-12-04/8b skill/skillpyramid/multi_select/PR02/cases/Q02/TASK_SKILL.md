# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attribute combinations, inspecting required checks, and submitting findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute pairs.
2. Inspect each applicable check using the inspect tool.
3. Compile findings and evidence IDs from inspections.
4. Submit a decision based on inspection results.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes. Verify applicant's name matches the credential.
- **Check B (Account Ownership)**: Applicable if `supplier_tier` is **premium** (current profile) or `settlement_region` is **domestic** (current profile).
- **Check C (Direct Settlement Documents)**: Applicable if `settlement_channel` is **direct** (current profile).
- **Check E (Data Processing Terms)**: Applicable if `data_access` is **anonymous** or **personal** (current profile: anonymous).

## Execution Checklist
1. **Inspect Check A** (Entity Identity) using `inspect("P1", "A")`.  
   - **Finding**: Consistent if applicant's name matches the credential.  
   - **Evidence ID**: M1.

2. **Inspect Check B** (Account Ownership) using `inspect("P1", "B")`.  
   - **Finding**: Consistent if account owner's entity ID matches.  
   - **Evidence ID**: M2.

3. **Inspect Check C** (Direct Settlement Documents) using `inspect("P1", "C")`.  
   - **Finding**: Valid if document number, issuer verification, and validity on application date are correct.  
   - **Evidence ID**: M3.

4. **Inspect Check E** (Data Processing Terms) using `inspect("P1", "E")`.  
   - **Finding**: Consistent if purpose limitations, access controls, and deletion terms are present.  
   - **Evidence ID**: M5.

5. **Submit Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})` based on findings.

## Cautions
- **Defective Findings**: Continue inspecting all applicable checks even after finding defects.  
- **Attribute Dependencies**: Ensure checks are selected based on the correct attribute pairs (e.g., `supplier_tier: premium` for Check B).  
- **Material Validity**: Defective material (e.g., invalid credentials) does not invalidate applicability but may require `request_changes`.

Current observations and environment feedback always override this skill.