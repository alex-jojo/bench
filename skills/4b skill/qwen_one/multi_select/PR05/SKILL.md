

### Reusable Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Rule**: Always applicable regardless of attributes.  
   - **Evidence**: Applied in all trajectories (e.g., R01, R02, R03, R04, R05, R07, R13, R15, R17, R19, R20).

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Rule**: Always applicable regardless of attributes.  
   - **Evidence**: Applied in all trajectories (e.g., R01, R02, R03, R04, R05, R07, R11, R13, R15, R17, R19, R20).

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel == "direct"`**.  
   - **Rule**: Applicable only if the settlement channel is direct.  
   - **Evidence**: Applied in R02, R03, R04, R07, R08, R13, R14, R15, R19, R20 (all with `settlement_channel == "direct"`).

4. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel == "platform"`**.  
   - **Rule**: Applicable only if the settlement channel is platform.  
   - **Evidence**: Applied in R01, R02, R03, R04, R05, R06, R07, R08, R11, R12, R13, R15, R16, R17, R18, R19, R20 (all with `settlement_channel == "platform"`).

5. **Check E (Data Processing Terms)**  
   - **Required when `data_access != "none"`**.  
   - **Rule**: Applicable if data access is "personal" or "anonymous".  
   - **Evidence**: Applied in R02, R03, R05, R06, R07, R08, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 (all with `data_access != "none"`).

6. **Check F (Onsite Staff Credentials)**  
   - **Required when `data_access != "none"`**.  
   - **Rule**: Applicable if data access is "personal" or "anonymous".  
   - **Evidence**: Applied in R02, R03, R04, R05, R06, R07, R08, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 (all with `data_access != "none"`).

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Identify Attributes**:  
   Extract the five public attributes from the application:  
   - `settlement_region` (domestic/overseas)  
   - `settlement_channel` (direct/platform)  
   - `data_access` (none/anonymous/personal)  
   - `onsite_service` (true/false)  
   - `supplier_tier` (standard/premium)  

2. **Determine Applicable Checks**:  
   - **Check A**: Always apply.  
   - **Check B**: Always apply.  
   - **Check C**: Apply if `settlement_channel == "direct"`.  
   - **Check D**: Apply if `settlement_channel == "platform"`.  
   - **Check E**: Apply if `data_access != "none"`.  
   - **Check F**: Apply if `data_access != "none"`.  

3. **Inspect Checks**:  
   - For each applicable check, call `inspect(application_id, check_id)` and record the `finding` and `evidence_id`.  
   - If a check is not applicable (e.g., `settlement_channel == "direct"` but Check D is required), skip it.  

4. **Submit Report**:  
   - Include only applicable checks in the report.  
   - Use the findings and evidence IDs from the `inspect` calls.  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `account_owner_mismatch`), set the decision to `request_changes`.  
   - If all checks pass, set the decision to `approve`.  

5. **Handle Edge Cases**:  
   - If a check is not applicable (e.g., `settlement_channel == "direct"` but Check D is not required), it is not included in the report.  
   - If a check is applied but the finding is invalid (e.g., `direct_settlement_material_invalid`), the decision is `request_changes`.  

---

#### **Example for a New Application**

**Application Attributes**:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **Check A** (always required)  
- **Check B** (always required)  
- **Check C** (direct settlement channel)  
- **Check E** (data access is personal)  
- **Check F** (data access is personal)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

---

#### **Unresolved Cases**  
- **Check C and D**: Conflicting evidence in R05 (platform channel, Check C applied).  
- **Check F**: Applied in R02 (data access is personal, onsite_service is false).  

These cases require further analysis to confirm the exact conditions for applicability.