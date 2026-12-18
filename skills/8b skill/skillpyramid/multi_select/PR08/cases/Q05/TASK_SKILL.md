# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks (A-F) based on attributes like settlement_channel, data_access, onsite_service, and supplier_tier. Submit findings and a decision (approve/request_changes) using the inspect and submit_report tools.

## Possible Strategies
1. **Mandatory Checks**: Always inspect checks A (Entity Identity) and B (Account Ownership) using the shared atomic skill.  
2. **Conditional Checks**:  
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.  
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true` or `supplier_tier == "premium"`.  
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.  
3. **Submit Report**: Include findings for all applicable checks with evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Retrieved Lessons
- **Mandatory Checks (A/B)**: Always required, independent of other attributes.  
- **Conditional Checks (C/F/E)**: Triggered by specific attribute combinations (e.g., `settlement_channel`, `onsite_service`, `supplier_tier`).  
- **Defective Material**: Defective findings in conditional checks require `request_changes` but do not invalidate mandatory checks.

## Execution Checklist
1. **Inspect Check A**:  
   - Use `inspect("P1", "A")` to verify entity identity.  
   - Record finding and evidence_id from the result.  
2. **Inspect Check B**:  
   - Use `inspect("P1", "B")` to verify account ownership.  
   - Record finding and evidence_id from the result.  
3. **Inspect Check C**:  
   - Since `settlement_channel == "direct"`, use `inspect("P1", "C")` to validate direct settlement documents.  
   - Record finding and evidence_id from the result.  
4. **Inspect Check F**:  
   - Since `onsite_service == true` and `supplier_tier == "premium"`, use `inspect("P1", "F")` to verify onsite staff credentials.  
   - Record finding and evidence_id from the result.  
5. **Submit Report**:  
   - Compile findings for checks A, B, C, and F with their evidence IDs.  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})` based on findings.  

## Cautions
- **Mandatory Checks**: A and B must always be inspected, even if other attributes suggest otherwise.  
- **Attribute Dependencies**: Conditional checks (C/F/E) depend on specific attributes; ensure correct triggers are met.  
- **Defective Material**: If any conditional check findings are defective, use `request_changes` but continue inspecting other checks.  
- **Tool Limits**: Reserve one call for submission; avoid exceeding the 12-call budget.  

Current observations and environment feedback always override this skill.