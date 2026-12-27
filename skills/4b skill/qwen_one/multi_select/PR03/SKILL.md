

### Reusable Skill: Supplier Application Review Policy

#### **Applicable Checks and Rules**

1. **Check A (Entity Identity)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Observation**: All trajectories had a reward of 1 for this check, indicating it is always required.  

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Observation**: All trajectories had a reward of 1 for this check, indicating it is always required.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when** `settlement_channel = "direct"` **and** `data_access = "none"`.  
   - **Rule**: Required if the supplier uses direct payment and has no data access.  
   - **Observation**: Applied in cases where `settlement_channel` is direct and `data_access` is none (e.g., R01, R03, R04).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when** `settlement_channel = "platform"`.  
   - **Rule**: Required if the supplier uses platform-based payments.  
   - **Observation**: Applied in cases where `settlement_channel` is platform (e.g., R02, R05, R07).  

5. **Check E (Data Processing Terms)**  
   - **Always applicable**.  
   - **Rule**: Always required, regardless of attributes.  
   - **Observation**: All trajectories had a reward of 1 for this check, indicating it is always required.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when** `data_access = "anonymous"` **or** `data_access = "personal"`.  
   - **Rule**: Required if the supplier has access to anonymous or personal data.  
   - **Observation**: Applied in cases where `data_access` is not "none" (e.g., R02, R04, R06, R07).  

---

#### **Procedure for Applying the Rules**

1. **Inspect all applicable checks** based on the above rules.  
2. **Submit findings** for each check with its `finding` and `evidence_id` from the trajectory.  
3. **Decision**:  
   - **Approve** if all checks pass (findings are "consistent").  
   - **Request Changes** if any check has a defect (e.g., "account_owner_mismatch", "data_terms_missing", "onsite_qualification_invalid").  
4. **Include only applicable checks** in the report.  

---

#### **Example Report (Hypothetical Application)**

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

---

#### **Unresolved Cases**

- **Check C**: Conflicting evidence in R01 (settlement_channel = "direct", data_access = "none") where the check was not inspected.  
- **Check D**: Applied in R01 (settlement_channel = "direct") despite the rule being for "platform" settlements.  

These unresolved cases require further analysis of the policy's exceptions or additional trajectories.