---
name: multi-select-pr03-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Based on Observations (Trajectory R19)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: No clear dependency on attributes (e.g., `data_access` is "personal" here, but this may not be a rule).  
   - **Unresolved**: Whether this check is always required or conditional on attributes like `data_access`.  
   - **Evidence**: `{"check_id": "A", "finding": "consistent", "evidence_id": "V4"}`.

2. **Check B (Account Ownership)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: Likely required when `data_access` is "personal" **and** `supplier_tier` is "premium".  
   - **Unresolved**: Whether `supplier_tier` is a necessary condition or if `data_access` alone suffices.  
   - **Evidence**: `{"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V3"}`.

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `settlement_channel` is "direct" **and** `settlement_region` is "domestic".  
   - **Unresolved**: Whether it applies when `settlement_region` is "overseas" or `settlement_channel` is "platform".  
   - **Evidence**: `{"check_id": "C", "finding": "consistent", "evidence_id": "V5"}`.

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `settlement_channel` is "direct".  
   - **Unresolved**: Whether it applies when `settlement_channel` is "platform".  
   - **Evidence**: `{"check_id": "D", "finding": "consistent", "evidence_id": "V6"}`.

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applicable (reward = 1).  
   - **Established Conditions**: Required when `data_access` is "personal" **and** `supplier_tier` is "premium".  
   - **Unresolved**: Whether `supplier_tier` is a necessary condition.  
   - **Evidence**: `{"check_id": "E", "finding": "consistent", "evidence_id": "V2"}`.

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: Inapplicable (reward = 0).  
   - **Established Conditions**: Not required when `onsite_service` is `false`.  
   - **Unresolved**: Whether it applies when `onsite_service` is `true`.  
   - **Evidence**: `{"check_id": "F", "finding": "consistent", "evidence_id": "V1"}`.

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Check Dependencies**:  
   - Use the inferred rules to determine which checks apply to the current application.  
   - Example: If `data_access` is "personal" and `supplier_tier` is "premium", apply **Checks B, E**.  

2. **Inspect and Collect Evidence**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Record the `finding` and `evidence_id` from successful inspections.  

3. **Submit Report**:  
   - Include only applicable checks in the report with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` to finalize.  
   - Decision: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**  
- **Check A**: No clear attribute dependency; requires further examples.  
- **Check C**: Unclear if it applies to "platform" settlements or overseas domestic settlements.  
- **Check B and E**: Unclear if `supplier_tier` is a necessary condition.  

**Note**: A single example cannot establish an always/never rule. Use additional trajectories to refine these conditions.
