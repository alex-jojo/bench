# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and structured report submission based on predefined checks and public attributes.  

## Possible Strategies  
1. **Identify applicable checks** using public attributes (`settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Inspect each applicable check** using the `inspect` function.  
3. **Compile findings** and `evidence_id` from successful inspections.  
4. **Submit a report** with the correct decision (`approve` or `request_changes`).  

## Retrieved Lessons  
- **multi-select-pr05-r11**: Confirmed rules:  
  - Check **D** applies when `settlement_channel = platform`.  
  - Check **E** applies when `data_access = personal`.  
  - Check **B** applies when `data_access = personal` (and possibly `supplier_tier = standard`).  
- **multi-select-pr05-r15**: Confirmed rules:  
  - Check **B** applies when `supplier_tier = standard`.  
- **multi-select-pr05-r02**: Confirmed rules:  
  - Check **A** is always required (no counterexamples).  

## Execution Checklist  
1. **Identify public attributes**:  
   - `settlement_channel = platform`  
   - `data_access = personal`  
   - `supplier_tier = standard`  
   - `onsite_service = false`  

2. **Determine applicable checks**:  
   - **Check A**: Always required (no attribute dependency confirmed).  
   - **Check B**: Required when `data_access = personal` and `supplier_tier = standard`.  
   - **Check D**: Required when `settlement_channel = platform`.  
   - **Check E**: Required when `data_access = personal`.  
   - **Check C**: Not applicable (`settlement_channel ≠ direct`).  
   - **Check F**: Not applicable (`onsite_service = false`).  

3. **Inspect checks**:  
   - Call `inspect("P1", "A")` → returns `finding`, `evidence_id`.  
   - Call `inspect("P1", "B")` → returns `finding`, `evidence_id`.  
   - Call `inspect("P1", "D")` → returns `finding`, `evidence_id`.  
   - Call `inspect("P1", "E")` → returns `finding`, `evidence_id`.  

4. **Compile findings**:  
   - If any check returns `finding ≠ "consistent"` (e.g., `subject_identity_mismatch`, `platform_authorization_invalid`, `data_terms_missing`), set `decision = "request_changes"`.  
   - If all checks are `consistent`, set `decision = "approve"`.  

5. **Submit report**:  
   - Call `submit_report("P1", {  
     "checks": [  
       {"check_id": "A", "finding": "<finding_from_A>", "evidence_id": "<evidence_id_from_A>"},  
       {"check_id": "B", "finding": "<finding_from_B>", "evidence_id": "<evidence_id_from_B>"},  
       {"check_id": "D", "finding": "<finding_from_D>", "evidence_id": "<evidence_id_from_D>"},  
       {"check_id": "E", "finding": "<finding_from_E>", "evidence_id": "<evidence_id_from_E>"}  
     ],  
     "decision": "<approve/request_changes>"  
   })`.  

## Cautions  
- **Check A**: Always inspect, even if no attribute dependency is confirmed.  
- **Check B**: Confirmed for `data_access = personal` and `supplier_tier = standard`, but further data may refine this rule.  
- **Check D/E**: Do not inspect if their conditions are not met (`settlement_channel ≠ platform`, `data_access ≠ personal`).  
- **Budget**: Use at most 4 inspections and 1 submission (total 5 calls) to avoid exhausting the 12-call budget.  

Current observations and environment feedback always override this skill.