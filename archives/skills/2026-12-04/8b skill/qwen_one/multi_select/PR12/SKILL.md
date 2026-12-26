

### Reusable Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Attributes**: No dependency on any attributes.  
   - **Evidence**: Applied in all trajectories (R01–R20) with reward 1 or 0 (defective material).  
   - **Unresolved**: No counterexamples found; reward 0 in R06 may indicate defective material, not inapplicability.

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Attributes**: No dependency on any attributes.  
   - **Evidence**: Applied in all trajectories (R01–R20) with reward 1 or 0 (defective material).  
   - **Unresolved**: No counterexamples found.

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Required when `settlement_channel == "direct"`.  
   - **Attributes**: `settlement_channel` (direct).  
   - **Evidence**:  
     - Applied in R02 (direct, reward 1), R04 (direct, reward 1), R10 (platform, reward 1), R18 (direct, reward 0).  
     - Conflict in R18 (direct, reward 0) suggests unresolved conditions.  
   - **Unresolved**: Inapplicability in R18 (direct, reward 0) contradicts the rule.

4. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required when `settlement_channel == "platform"`.  
   - **Attributes**: `settlement_channel` (platform).  
   - **Evidence**:  
     - Applied in R01 (platform, reward 1), R03 (platform, reward 1), R05 (platform, reward 0), R06 (platform, reward 0).  
     - Conflict in R05 (platform, reward 0) suggests unresolved conditions.  
   - **Unresolved**: Inapplicability in R05 (platform, reward 0) contradicts the rule.

5. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access != "none"`.  
   - **Attributes**: `data_access` (not none).  
   - **Evidence**:  
     - Applied in R01 (anonymous, reward 1), R02 (anonymous, reward 1), R03 (anonymous, reward 1), R04 (personal, reward 1), R06 (none, reward 1).  
     - Conflict in R06 (none, reward 1) suggests unresolved conditions.  
   - **Unresolved**: Inapplicability in R06 (none, reward 1) contradicts the rule.

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required when `onsite_service == true`.  
   - **Attributes**: `onsite_service` (true).  
   - **Evidence**:  
     - Applied in R02 (true, reward 1), R10 (false, reward 1), R11 (true, reward 1), R14 (true, reward 1), R15 (true, reward 1), R17 (true, reward 1), R18 (true, reward 1), R19 (true, reward 1), R20 (true, reward 1).  
     - Conflict in R10 (false, reward 1) suggests unresolved conditions.  
   - **Unresolved**: Inapplicability in R10 (false, reward 1) contradicts the rule.

#### **Procedure for Applying Rules**
1. **Determine Applicability**:  
   - Use the above rules to select applicable checks based on the application's attributes.  
   - For unresolved cases (e.g., Check C in R18), include the check in the report but flag it as unresolved.  

2. **Inspect Checks**:  
   - Perform `inspect` calls for applicable checks in any order.  
   - Record findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., "onsite_qualification_invalid").  
   - Submit the report using `submit_report` after inspecting all applicable checks.  

#### **Unresolved Cases**
- **Check C**: Conflicting evidence in R18 (direct, reward 0).  
- **Check D**: Conflicting evidence in R05 (platform, reward 0).  
- **Check E**: Conflicting evidence in R06 (none, reward 1).  
- **Check F**: Conflicting evidence in R10 (false, reward 1).  

#### **Example Report**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```

**Note**: Adjust the report based on the actual findings from the inspection steps.