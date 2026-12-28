---
name: multi-select-pr04-r17
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Supported Rules**  
1. **Check A (Entity identity)**: Always applicable.  
   - **Condition**: No attribute dependency.  
   - **Evidence**: Trajectory R17, step 1 (reward 1).  
   - **Finding**: Consistent (applicant name matches credential).  

2. **Check B (Account ownership)**: Always applicable.  
   - **Condition**: No attribute dependency.  
   - **Evidence**: Trajectory R17, step 5 (reward 1).  
   - **Finding**: Account owner mismatch (entity IDs differ).  

3. **Check C (Direct settlement documents)**:  
   - **Applicable if** `settlement_region` is **overseas** and `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R17, step 2 (reward 1).  
   - **Finding**: Consistent (certificate valid, issuer verified).  

4. **Check E (Data processing terms)**:  
   - **Applicable if** `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R17, step 3 (reward 1).  
   - **Finding**: Consistent (terms include purpose limitation, access control, deletion).  

5. **Check F (Onsite staff credentials)**:  
   - **Applicable if** `onsite_service` is **true** and `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R17, step 4 (reward 1).  
   - **Finding**: Consistent (employer matches, credential valid).  

---

### Unresolved Cases  
- **Check D (Platform payment authorization)**: No evidence in trajectory R17.  
  - **Possibility**: May depend on `settlement_channel` (platform vs. direct) or `supplier_tier` (premium vs. standard).  
  - **Untested**: Trajectory lacks data for this check.  

- **Check B (Account ownership)**: No attribute-based dependency (e.g., `supplier_tier` or `settlement_region`).  
  - **Untested**: Policy may vary, but trajectory R17 confirms it is always applicable.  

---

### Report Submission Procedure  
1. **Inspect all applicable checks** (A, B, C, E, F) in any order.  
2. **Include findings and evidence IDs** from successful inspections.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., check B's account owner mismatch).  
4. **Example**:  
   ```json
   {
     "checks": [
       {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
       {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"},
       {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
       {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
       {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
     ],
     "decision": "request_changes"
   }
   ```  
   - **Note**: Only include checks with confirmed applicability (reward 1) and findings.  

---

### Key Policy Notes  
- **Always apply checks** A, B, C, E, F based on fixed rules.  
- **Check D** remains untested; its applicability depends on unresolved attributes (e.g., `settlement_channel` or `supplier_tier`).  
- **Uninspected checks** (e.g., D) are not included in the report.
