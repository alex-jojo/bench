# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by evaluating checks based on attribute combinations, inspecting materials, and submitting a report with findings and decision.

## Possible Strategies
1. Use attribute combinations to determine applicable checks (e.g., `data_access` + `supplier_tier` for Check E).
2. Inspect applicable checks using the `inspect` tool, collecting findings and evidence IDs.
3. Submit a report with findings and decision based on material consistency.

## Retrieved Lessons
- **Check E (Data processing terms)** applies when `data_access = "personal"` and `supplier_tier = "premium"` (confirmed in trajectory R05).
- **Check B (Account ownership)** applies when `supplier_tier = "premium"` (confirmed in trajectory R05).
- **Check D (Platform payment authorization)** applies when `settlement_channel = "platform"` (confirmed in trajectory R05).
- **Check A (Entity identity)** is always applicable (confirmed in trajectory R14).
- **Check F (Onsite staff credentials)** does not apply since `onsite_service = false`.

## Execution Checklist
1. **Check A (Entity identity)**  
   - **Condition**: Always applicable.  
   - **Action**: `inspect("P1", "A")`  
   - **Evidence ID**: M1  

2. **Check B (Account ownership)**  
   - **Condition**: `supplier_tier = "premium"`.  
   - **Action**: `inspect("P1", "B")`  
   - **Evidence ID**: M2  

3. **Check D (Platform payment authorization)**  
   - **Condition**: `settlement_channel = "platform"`.  
   - **Action**: `inspect("P1", "D")`  
   - **Evidence ID**: M4  

4. **Check E (Data processing terms)**  
   - **Condition**: `data_access = "personal"` and `supplier_tier = "premium"`.  
   - **Action**: `inspect("P1", "E")`  
   - **Evidence ID**: M5  

5. **Submit Report**  
   - **Action**: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "M5"}  
       ],  
       "decision": "request_changes"  
     })`  

## Cautions
- Ensure checks are evaluated based on exact attribute combinations (e.g., `data_access` and `supplier_tier` for Check E).  
- Reserve one call for `submit_report` and avoid exceeding the 12-call budget.  
- Use `request_changes` if any check has a defective finding (e.g., `data_terms_missing` for Check E).  
Current observations and environment feedback always override this skill.