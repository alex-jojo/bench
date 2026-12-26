---
name: multi-select-pr06-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Observations from Trajectory R19)

1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was applicable (reward 1).  

2. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was applicable (reward 1).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is `direct`.  
   - **Observation**: In R19, `settlement_channel` was `platform`, and the check was **not** applicable (reward 0).  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is `platform`.  
   - **Observation**: In R19, `settlement_channel` was `platform`, and the check was applicable (reward 1).  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is `personal`.  
   - **Observation**: In R19, `data_access` was `anonymous`, and the check was **not** applicable (reward 0).  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Observation**: In R19, `onsite_service` was `false`, and the check was **not** applicable (reward 0).  

---

#### Procedure for Applying Rules and Submitting the Report

1. **Inspect Checks Based on Attributes**:  
   - Use the observed conditions above to determine which checks are required for the current application.  
   - Example: If `data_access` is `anonymous`, inspect checks A, B, and E (but E may be inapplicable).  

2. **Collect Findings and Evidence IDs**:  
   - For each applicable check, call `inspect(application_id, check_id)` and record the `finding` and `evidence_id` from the response.  

3. **Submit Report**:  
   - Include **only** applicable checks in the report, with their findings and evidence IDs.  
   - If any applicable check has a **defective** finding (e.g., `inconsistent`), set the decision to `request_changes`.  
   - If all applicable checks are consistent, set the decision to `approve`.  

---

#### Unresolved Cases and Limitations

- **Single-Example Constraints**: These rules are inferred from one trajectory (R19). A single example cannot establish universal "always" or "never" rules.  
- **Untested Scenarios**:  
  - Check B’s applicability when `data_access` is `none`.  
  - Check E’s applicability when `data_access` is `personal`.  
  - Check C’s applicability when `settlement_channel` is `direct`.  
  - Check F’s applicability when `onsite_service` is `true`.  
- **No Conflicts Observed**: No contradictions in the current data.  

---

#### Example Application

For an application with:  
```json
{
  "data_access": "personal",
  "settlement_channel": "platform",
  "onsite_service": true
}
```  
**Required Checks**: A, B, D, E, F.  
**Unrequired Checks**: C.  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "...", "evidence_id": "..."},
    {"check_id": "B", "finding": "...", "evidence_id": "..."},
    {"check_id": "D", "finding": "...", "evidence_id": "..."},
    {"check_id": "E", "finding": "...", "evidence_id": "..."},
    {"check_id": "F", "finding": "...", "evidence_id": "..." }
  ],
  "decision": "approve"  // or "request_changes" if any finding is defective
}
```  

**Note**: Always verify findings for defects before finalizing the decision.
