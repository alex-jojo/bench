---
name: multi-select-pr10-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R08)**

1. **Check A (Entity identity)**  
   - **Applicable when**: Applicant's name matches the credential name (observed as consistent in this case).  
   - **Observation**: Reward = 1 (applicable) in this instance.  
   - **Unresolved**: No rule is confirmed due to single data point. Could be always required or depend on other attributes (e.g., `supplier_tier` or `data_access`).

2. **Check B (Account ownership)**  
   - **Applicable when**: `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) when applicant and account owner entity IDs matched.  
   - **Unresolved**: Whether `supplier_tier` or `data_access` alone is sufficient.

3. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel` is **direct** (observed in this case).  
   - **Observation**: Reward = 1 (applicable) with valid certificate details.  
   - **Confirmed**: Required when `settlement_channel` is **direct**.

4. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) in this instance.  
   - **Confirmed**: Not required when `settlement_channel` is **direct**.

5. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous** or **personal** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `data_access` is **none**.  
   - **Confirmed**: Not required when `data_access` is **none**.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true** (not the case here).  
   - **Observation**: Reward = 0 (inapplicable) when `onsite_service` is **false**.  
   - **Confirmed**: Not required when `onsite_service` is **false**.

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Inspect checks based on attributes**:
   - **Check C**: Always inspect if `settlement_channel` is **direct**.
   - **Check B**: Inspect if `data_access` is **none** and `supplier_tier` is **standard** (observed in this case).
   - **Check A**: Inspect if applicant name matches credential name (single data point suggests applicability).
   - **Check E**: Skip if `data_access` is **none**.
   - **Check D**: Skip if `settlement_channel` is **direct**.
   - **Check F**: Skip if `onsite_service` is **false**.

2. **Report only applicable checks**:
   - Include findings and evidence IDs from successful inspections.
   - Use `request_changes` if any applicable check has a **defective** finding (e.g., inconsistent data).
   - Submit with `submit_report` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Check A**: No rule confirmed (only one data point). Could be always required or depend on other attributes.
- **Check B**: Unclear if `supplier_tier` or `data_access` alone is sufficient for applicability.
- **Other checks**: Rules are confirmed based on this trajectory but require validation with additional data.

#### **Example from Trajectory R08**
- **Applicable checks**: A, B, C (but report only included B and C, possibly an error).
- **Decision**: `approve` if all applicable checks are consistent (as in this case).  

**Cite**: Trajectory R08, steps 1–7.
