# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based check applicability rules and submit findings according to organizational policy.  

## Possible Strategies  
1. Map profile attributes to applicable checks using Boolean functions of at most two attributes.  
2. Execute inspections for all applicable checks.  
3. Aggregate findings and evidence.  
4. Submit report with approve or request_changes decision.  

## Retrieved Lessons  
- **multi-select-pr12-r05**: Focus on data access, settlement channel, and tier attributes for check applicability.  
- **multi-select-pr12-r18**: Platform settlement channel requires specific authorization checks.  
- **multi-select-pr12-r02**: Personal data access requires verification of data processing terms.  

## Execution Checklist  
1. **Identify applicable checks based on profile attributes**:  
   - **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform** (current profile: platform).  
   - **Check E (Data processing terms)** applies when `data_access` is **personal** (current profile: personal).  
   - **Check A (Entity identity)**: No explicit attribute rule confirmed; unresolved in retrieved skills.  
   - **Check B (Account ownership)**: No explicit attribute rule confirmed; unresolved in retrieved skills.  
   - **Check C (Direct settlement documents)**: Not applicable (`settlement_channel` is platform, not direct).  
   - **Check F (Onsite staff credentials)**: Not applicable (`onsite_service` is false).  

2. **Execute inspect calls for applicable checks**:  
   - `inspect("P1", "D")` (Platform payment authorization).  
   - `inspect("P1", "E")` (Data processing terms).  

3. **Evaluate findings**:  
   - If any finding is defective (e.g., `platform_authorization_invalid` or `data_terms_missing`), use `request_changes`.  
   - If all findings are consistent, use `approve`.  

4. **Submit report with**:  
   - Applicable checks: D and E.  
   - Findings and evidence IDs from inspections.  
   - Decision: `approve` or `request_changes` based on findings.  

## Cautions  
- Never assume check applicability based on check names alone (e.g., "Platform payment authorization" does not automatically apply for platform channels without evidence).  
- Must complete all applicable checks even if defects are found.  
- Must use exactly 12 calls, including submission.  
- Must follow strict attribute-based applicability rules (e.g., Check D depends only on `settlement_channel`).  

Current observations and environment feedback always override this skill.