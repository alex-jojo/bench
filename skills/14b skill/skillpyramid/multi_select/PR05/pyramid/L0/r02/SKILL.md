---
name: multi-select-pr05-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observations from Trajectory R02)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `data_access` is **personal** (as in this case).  
   - **Unresolved**: No data on whether this applies when `data_access` is `none` or `anonymous`.  
   - **Rule**: Likely required when `data_access` is **personal**, but this is provisional (only one example).

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (as in this case).  
   - **Unresolved**: No data on whether this applies to `standard` tier.  
   - **Rule**: Likely required when `supplier_tier` is **premium**, but untested for other tiers.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied when `settlement_channel` is **direct** (as in this case).  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Confirmed**: Supported by this example.

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not applied (reward 0) when `settlement_channel` is **direct**.  
   - **Rule**: Likely required when `settlement_channel` is **platform** (untested in this case).  
   - **Unresolved**: No evidence for `platform` channel.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **personal** (as in this case).  
   - **Rule**: Required when `data_access` is **personal**.  
   - **Confirmed**: Supported by this example.

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not applied (reward 0) when `onsite_service` is **false**.  
   - **Rule**: Likely required when `onsite_service` is **true** (untested in this case).  
   - **Unresolved**: No evidence for `true` value.

---

### **Procedure for Applying Rules and Submitting Reports**

1. **Identify Attributes**: For the current application, note the values of:  
   - `settlement_region`  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  
   - `supplier_tier`  

2. **Determine Applicable Checks**:  
   - **Check A**: Apply if `data_access` is **personal**.  
   - **Check B**: Apply if `supplier_tier` is **premium**.  
   - **Check C**: Apply if `settlement_channel` is **direct**.  
   - **Check D**: Apply if `settlement_channel` is **platform**.  
   - **Check E**: Apply if `data_access` is **personal**.  
   - **Check F**: Apply if `onsite_service` is **true**.  

3. **Inspect and Report**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report` only if all applicable checks are consistent (i.e., no defective findings).  

4. **Decision Logic**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any defective findings are present (e.g., missing terms, mismatched IDs).  

---

### **Unresolved Cases and Limitations**  
- **Check A/B**: Rules are provisional due to limited data (only one example).  
- **Check D/F**: No evidence for `platform` or `true` conditions.  
- **Check B**: Tier dependency untested for `standard`.  

**Cite**: Trajectory R02, steps 1–6 (evidence IDs V1–V6).  
**Note**: A single example cannot establish an always/never rule. Re-evaluate with additional data.
