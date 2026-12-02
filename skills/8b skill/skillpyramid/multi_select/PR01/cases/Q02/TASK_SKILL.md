# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review the supplier application by determining applicable checks (A-F) based on public attributes, inspecting required materials, and submitting a report with findings and decision.  

## Possible Strategies  
1. Use attribute-based rules to identify applicable checks (A, B, C for this application).  
2. Inspect all applicable checks in any order, prioritizing always-required checks (A, B).  
3. Collect findings and evidence IDs from successful inspections.  
4. Submit a report with findings and decision (approve/request_changes).  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**:  
  - Always inspect checks **A** (Entity Identity) and **B** (Account Ownership).  
  - Inspect **C** (Direct Settlement Documents) when `settlement_channel == "direct"`.  
  - Skip **D** (Platform Payment Authorization) since `settlement_channel != "platform"`.  
  - Skip **E** (Data Processing Terms) since `data_access != "personal"`.  
  - Skip **F** (Onsite Staff Credentials) since `onsite_service == false`.  

## Execution Checklist  
1. **Inspect Check A** (`application_id="P1"`, `check_id="A"`):  
   - Verify applicant's name matches credential.  
   - Record finding (e.g., `consistent` or `subject_identity_mismatch`).  
   - Collect evidence ID from inspection result.  

2. **Inspect Check B** (`application_id="P1"`, `check_id="B"`):  
   - Compare account owner's entity ID with applicant's.  
   - Record finding (e.g., `consistent` or `account_owner_mismatch`).  
   - Collect evidence ID from inspection result.  

3. **Inspect Check C** (`application_id="P1"`, `check_id="C"`):  
   - Validate direct settlement documents (number, issuer, validity).  
   - Record finding (e.g., `consistent` or `direct_settlement_material_invalid`).  
   - Collect evidence ID from inspection result.  

4. **Submit Report**:  
   - Include all applicable checks (A, B, C) with findings and evidence IDs.  
   - Decision:  
     - `approve` if all findings are `consistent`.  
     - `request_changes` if any finding is defective (e.g., mismatches, invalid materials).  

## Cautions  
- Ensure **checks C and D are mutually exclusive** (only inspect C here).  
- Complete all applicable checks even after defects (per policy).  
- Use `submit_report` only after inspecting all required checks.  
- Do not inspect checks not specified by attribute rules (e.g., skip E/F).  
- Monitor tool_call_budget (max 12 calls).  

Current observations and environment feedback always override this skill.