# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting mandatory entity checks (A and B) first, then conditional checks (C, E) based on attributes like settlement_channel and data_access. Submit a decision based on findings.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on application attributes:
   - Check C (Direct Settlement Documents) if settlement_channel is "direct"
   - Check E (Data Processing Terms) if data_access is "personal"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first for entity verification (from multi-select-pr07-r19)
- Conditional checks depend on specific attributes like settlement_channel and data_access (from multi-select-pr07-r14)
- Mandatory checks must precede conditional evaluations (from multi-select-pr07-r05)
- Use inspect for all checks and submit_report for final decision (from multi-select-pr07-r13)

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Verify applicant name matches credential  
   - Use `inspect("P1", "A")`  

2. **Inspect Check B (Account Ownership)**  
   - Compare applicant entity ID with account owner  
   - Use `inspect("P1", "B")`  

3. **Inspect Check C (Direct Settlement Documents)**  
   - Validate document number, issuer verification, and validity  
   - Use `inspect("P1", "C")` (required because settlement_channel is "direct")  

4. **Inspect Check E (Data Processing Terms)**  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Use `inspect("P1", "E")` (required because data_access is "personal")  

5. **Submit Report**  
   - Include findings from A, B, C, and E  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  

## Cautions
- Tool_call_budget limits inspections (12 calls total)
- Defective materials require inspection but don't automatically invalidate checks
- Always execute mandatory checks (A/B) before conditional checks (C/E)
- Onsite_service is false, so check F is not applicable

Current observations and environment feedback always override this skill.