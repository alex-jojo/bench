---
name: multi-select-pr11-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R05)**

**Check C: Direct settlement documents**  
- **Required when**: `settlement_channel` is **direct**.  
- **Evidence**: Not required in this case (`settlement_channel` = "platform").  
- **Unresolved**: No evidence to confirm if required for other `settlement_channel` values (e.g., "platform" or "overseas").  

**Check D: Platform payment authorization**  
- **Required when**: `settlement_channel` is **platform**.  
- **Observation**: Applied here (`settlement_channel` = "platform") and found consistent.  
- **Unresolved**: No evidence to confirm if required for other `settlement_channel` values.  

**Check E: Data processing terms**  
- **Required when**: `data_access` is **anonymous** or **personal** (i.e., not "none").  
- **Observation**: Applied here (`data_access` = "anonymous") and found consistent.  
- **Unresolved**: No evidence to confirm if required for `data_access` = "none".  

**Check F: Onsite staff credentials**  
- **Required when**: `onsite_service` is **true**.  
- **Observation**: Not applied here (`onsite_service` = "false").  
- **Unresolved**: No evidence to confirm if required for `onsite_service` = "true".  

**Checks A and B**:  
- **No applicable conditions inferred** from this trajectory.  
- **Unresolved**: No evidence to determine their dependency on attributes (e.g., `supplier_tier`, `settlement_region`).  

---

#### **Procedure for Applying Rules**  
1. **Check C**: Inspect if `settlement_channel` is "direct".  
2. **Check D**: Inspect if `settlement_channel` is "platform".  
3. **Check E**: Inspect if `data_access` is "anonymous" or "personal".  
4. **Check F**: Inspect if `onsite_service` is "true".  
5. **Checks A and B**: Require further data to determine conditions.  

#### **Report Submission**  
- Include only checks with confirmed applicability (e.g., D and E in this case).  
- Use findings and evidence IDs from successful inspections.  
- Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

#### **Unresolved Cases**  
- **Checks A and B**: Conditions not determined by this trajectory.  
- **Check C**: Not tested for "platform" or "overseas" `settlement_channel`.  
- **Check F**: Not tested for `onsite_service` = "true".  

Cite: Trajectory **R05** (steps 1–5).
