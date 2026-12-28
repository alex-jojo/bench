---
name: multi-select-pr10-r10
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R10`, step 6: Reward `1` (applicable) when `supplier_tier` is **premium**.  
   - **Finding**: Consistent (no defect).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory `R10`, step 4: Reward `1` (applicable) when `supplier_tier` is **premium**.  
   - **Finding**: Consistent (no defect).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R10`, step 2: Reward `1` (applicable) when `settlement_channel` is **direct**.  
   - **Finding**: `direct_settlement_material_invalid` (defective).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Trajectory `R10`, step 5: Reward `1` (applicable) when `onsite_service` is **true**.  
   - **Finding**: Consistent (no defect).  

5. **Check D (Platform Payment Authorization)**  
   - **Not applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R10`, step 1: Reward `0` (inapplicable) when `settlement_channel` is **direct**.  

6. **Check E (Data Processing Terms)**  
   - **Not applicable when**: `data_access` is **anonymous**.  
   - **Evidence**: Trajectory `R10`, step 3: Reward `0` (inapplicable) when `data_access` is **anonymous**.  

---

#### **Unresolved Possibilities**
- **Check E**: While the application has `data_access: anonymous`, the check was inspected and found "consistent" (no defect). However, the reward was `0`, indicating inapplicability. This suggests **Check E is not required when `data_access` is anonymous**, despite the terms being present.  
- **Check D**: The check was not applied when `settlement_channel` is **direct**, aligning with the policy that platform payments are only required for `settlement_channel: platform`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check applicability**:  
   - **Check A/B**: Apply if `supplier_tier` is **premium**.  
   - **Check C**: Apply if `settlement_channel` is **direct**.  
   - **Check F**: Apply if `onsite_service` is **true**.  
   - **Check D/E**: Do not apply if `settlement_channel` is **direct** or `data_access` is **anonymous**, respectively.  
3. **Inspect checks**: Use `inspect()` for applicable checks.  
4. **Submit report**: Include only applicable checks with findings and evidence IDs. If any check is defective (e.g., Check C), use `request_changes`.  

---

#### **Final Report Example**
```json
{
  "checks": [
    { "check_id": "A", "finding": "consistent", "evidence_id": "V6" },
    { "check_id": "B", "finding": "consistent", "evidence_id": "V4" },
    { "check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V2" },
    { "check_id": "F", "finding": "consistent", "evidence_id": "V5" }
  ],
  "decision": "request_changes"
}
```  

**Note**: This report includes only applicable checks (A, B, C, F) and excludes D (inapplicable) and E (inapplicable).
