# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review using Boolean functions of up to two public attributes to determine check applicability.  

## Possible Strategies  
1. Map checks (A-F) to attributes using observed rules (e.g., Check D applies when `settlement_channel` is platform).  
2. Inspect all applicable checks using `inspect(application_id, check_id)`.  
3. Submit findings with `submit_report`, using only applicable checks and their evidence IDs.  

## Retrieved Lessons  
- **multi-select-pr10-r16**: Checks A/B apply when `data_access ≠ none`; Check D applies when `settlement_channel = platform`; Check F applies when `onsite_service = true`.  
- **multi-select-pr10-r04**: Avoid assuming check applicability based on names (e.g., "Platform Payment Authorization" does not imply applicability for `direct` settlement).  
- **multi-select-pr10-r02**: Inspect all checks even if defects are found; report must include only applicable checks.  

## Execution Checklist  
1. **Identify attributes**:  
   - `settlement_channel = platform` → Check D applies.  
   - `data_access = anonymous` → Checks A/B apply (since `data_access ≠ none`).  
   - `onsite_service = true` → Check F applies.  
   - `settlement_channel ≠ direct` → Skip Check C.  
   - `data_access ≠ personal` → Skip Check E.  

2. **Inspect applicable checks**:  
   - Use `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "D")`, `inspect("P1", "F")`.  

3. **Compile findings**:  
   - Include `finding` and `evidence_id` from each inspection.  

4. **Submit report**:  
   - If all findings are `consistent`, set `decision: approve`.  
   - If any finding is defective (e.g., `platform_authorization_invalid`), set `decision: request_changes`.  

## Cautions  
- **Do not assume** checks are required based on attribute names (e.g., "Platform Payment Authorization" does not automatically apply for `platform` settlements).  
- **Must inspect all applicable checks** even if defects are found.  
- **Report must include only applicable checks** with their evidence IDs; extra or duplicate entries earn zero credit.  

Current observations and environment feedback always override this skill.