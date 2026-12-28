---
name: multi-select-pr06-r06
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Determining Applicability of Checks Based on Supplier Attributes**

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Applicable when** `data_access` is `personal` **and** `supplier_tier` is `premium`.  
   - **Observation:** In the trajectory, Check A was applied (rewarded 1) for application P1 with `data_access: personal` and `supplier_tier: premium`.  
   - **Untested Possibility:** Could Check A be required regardless of attributes? The evidence does not rule this out, but the policy requires checks to depend on at most two attributes, so this is preserved as an alternative explanation.  

2. **Check B (Account Ownership):**  
   - **Applicable when** `data_access` is `personal` **and** `supplier_tier` is `premium`.  
   - **Observation:** Check B was applied (rewarded 1) for P1, resulting in a mismatch.  
   - **Untested Possibility:** Could Check B depend on `settlement_region` or `settlement_channel`? The evidence does not confirm this, so it remains untested.  

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is `direct`.  
   - **Observation:** Check C was applied (rewarded 1) for P1, where `settlement_channel: direct`.  
   - **Untested Possibility:** Could Check C depend on `settlement_region`? The evidence does not rule this out, but the policy limits checks to two attributes.  

4. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is `personal`.  
   - **Observation:** Check E was applied (rewarded 1) for P1, where `data_access: personal`.  
   - **Untested Possibility:** Could Check E depend on `supplier_tier`? The evidence does not confirm this, so it remains untested.  

5. **Check F (Onsite Staff Credentials):**  
   - **Applicable when** `onsite_service` is `true`.  
   - **Observation:** Check F was not inspected in the trajectory (no evidence). The application has `onsite_service: false`, so it is **not applicable** here.  
   - **Untested Possibility:** Could Check F depend on `supplier_tier`? The evidence does not confirm this, but the policy requires checks to depend on at most two attributes.  

**Key Evidence from Trajectory (R06):**  
- **Check A:** Applied for P1 (data_access: personal, supplier_tier: premium).  
- **Check B:** Applied for P1 (data_access: personal, supplier_tier: premium), resulting in a mismatch.  
- **Check C:** Applied for P1 (settlement_channel: direct).  
- **Check E:** Applied for P1 (data_access: personal).  

**Unresolved Cases:**  
- Check A’s applicability could depend on other attributes (e.g., `settlement_region` or `supplier_tier`).  
- Check B’s applicability could involve `settlement_region` or `settlement_channel`.  
- Check F’s applicability is untested in this case but is **not required** when `onsite_service` is `false`.  

**Procedure for New Applications:**  
1. For each check, evaluate the two attributes it depends on (e.g., `data_access` and `supplier_tier` for Check A).  
2. Inspect all applicable checks, even if defects are found.  
3. Submit a report with findings, evidence IDs, and a decision (`approve` or `request_changes`).  

**Final Report Example (for P1):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note:** This skill is based on the trajectory provided and preserves alternative explanations where evidence is insufficient.
