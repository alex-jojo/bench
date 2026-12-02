

### Reusable Skill for Supplier Application Review

#### **Check Applicability Rules**
Each check is required based on the following conditions:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Evidence*: Applied in all trajectories (e.g., R01, R02, R03) with reward 1 when valid.

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - *Evidence*: Applied in all trajectories (e.g., R01, R02, R03) with reward 1 when valid.

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - *Evidence*:  
     - R01 (direct, reward 1), R03 (direct, reward 1), R08 (direct, reward 1).  
     - R02 (platform, reward 0), R10 (platform, reward 0).  

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - *Evidence*:  
     - R02 (platform, reward 1), R04 (platform, reward 1), R07 (platform, reward 1).  
     - R01 (direct, reward 0), R08 (direct, reward 0).  

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is `personal` or `anonymous`** (i.e., not `none`).  
   - *Evidence*:  
     - R01 (personal, reward 1), R02 (anonymous, reward 1), R10 (anonymous, reward 1).  
     - R15 (data_access `none`, reward 0).  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - *Evidence*:  
     - R05 (onsite_service `true`, reward 1), R08 (onsite_service `true`, reward 1).  
     - R01 (onsite_service `false`, reward 0), R13 (onsite_service `false`, reward 0).  

---

#### **Procedure for Submitting the Report**
1. **Inspect all applicable checks** based on the above rules.  
   - Example: For an application with `settlement_channel: direct`, `data_access: personal`, and `onsite_service: true`, apply **Checks A, B, C, E, F**.  

2. **Record findings and evidence IDs** from each inspection.  
   - Use the returned `finding` and `evidence_id` from `inspect()` for the report.  

3. **Submit the report** with:  
   - All applicable checks (with their findings and evidence IDs).  
   - **Decision**:  
     - `approve` if all applicable checks have `finding: consistent`.  
     - `request_changes` if any applicable check has a defective finding (e.g., `direct_settlement_material_invalid`, `onsite_qualification_invalid`).  

4. **Finalize with `submit_report()`** after completing all applicable checks.  

---

#### **Unresolved Cases**
- **Check C**: No counterexamples found, but ensure `settlement_channel` is explicitly `direct`.  
- **Check E**: Confirmed for `personal`/`anonymous`; no data on `none` being required.  
- **Check F**: Confirmed for `true` `onsite_service`; no data on `false` being required.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_region": "domestic",
  "settlement_channel": "direct",
  "data_access": "personal",
  "onsite_service": true,
  "supplier_tier": "premium"
}
```  
**Applicable Checks**: A, B, C, E, F.  
**Report**: Include findings from these checks. If all are consistent, approve. Otherwise, request changes.