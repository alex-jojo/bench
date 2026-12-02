

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Applicable Always**  
   - *Condition*: Always required, regardless of other attributes.  
   - *Evidence*: All trajectories (R01–R20) applied Check A without exceptions.  

2. **Check B (Account Ownership)**  
   - **Applicable Always**  
   - *Condition*: Always required, regardless of other attributes.  
   - *Evidence*: All trajectories (R01–R20) applied Check B without exceptions.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable When**: `settlement_channel == "direct"`  
   - *Evidence*:  
     - Applied in R02, R03, R06, R07, R08, R10, R11, R14, R16, R19 (all with `settlement_channel == "direct"`).  
     - Not applied in R01, R04, R05, R12, R13, R15, R17, R18, R20 (all with `settlement_channel != "direct"`).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable When**: `settlement_channel == "platform"`  
   - *Evidence*:  
     - Applied in R01, R05, R09, R11, R14, R16, R19 (all with `settlement_channel == "platform"`).  
     - Not applied in R02, R03, R04, R06, R07, R08, R10, R12, R13, R15, R17, R18, R20 (all with `settlement_channel != "platform"`).  

5. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access != "none"`  
   - *Evidence*:  
     - Applied in R02, R03, R05, R06, R09, R10, R11, R14, R16, R19 (all with `data_access == "personal"` or `"anonymous"`).  
     - Not applied in R01, R04, R12, R13, R15, R17, R18, R20 (all with `data_access == "none"`).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service == true`  
   - *Evidence*:  
     - Applied in R03, R07, R10, R11, R14, R16, R19 (all with `onsite_service == true`).  
     - Not applied in R01, R02, R04, R05, R06, R08, R09, R12, R13, R15, R17, R18, R20 (all with `onsite_service == false`).  

---

#### **Procedure for Applying the Rules**
1. **Determine Applicable Checks**  
   - Use the above rules to identify which checks are required based on the application's attributes.  
   - For example:  
     - If `settlement_channel == "direct"`, apply Check C.  
     - If `data_access == "personal"`, apply Check E.  
     - If `onsite_service == true`, apply Check F.  

2. **Inspect Checks in Any Order**  
   - Each check is independent and can be inspected sequentially.  
   - Ensure all applicable checks are completed, even if a defect is found.  

3. **Submit the Report**  
   - Include only applicable checks with their findings and evidence IDs.  
   - Decide `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check E**: In R11, the application had `data_access == "personal"` (applicable), but the reward for Check E was 0. This may indicate a material defect (e.g., incomplete terms), but the rule for applicability remains valid.  
- **Check B**: No clear attribute dependency, but it is always applied. This aligns with the policy of requiring checks regardless of attributes.  

---

#### **Example Application**
For an application with:  
- `settlement_channel == "direct"`  
- `data_access == "personal"`  
- `onsite_service == true`  
- `supplier_tier == "standard"`  
- `settlement_region == "domestic"`  

**Applicable Checks**: A, B, C, E, F.  
**Non-Applicable Checks**: D.  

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