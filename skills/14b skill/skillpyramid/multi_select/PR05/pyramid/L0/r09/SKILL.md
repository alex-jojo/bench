---
name: multi-select-pr05-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Attribute Dependency**: Possibly **onsite_service = true** (since the application includes onsite service).  
   - **Unresolved**: Single example; no definitive rule. Could also depend on other attributes like `data_access` or `supplier_tier`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: No clear dependency in this case. May be **always required** or depend on `supplier_tier` (e.g., "standard" in this case).  
   - **Unresolved**: Requires more data to confirm.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Untested Possibility**: Likely applies when **settlement_channel = direct** (not tested here, as the channel is "platform").  
   - **Evidence Rules Out**: Not required for "platform" settlements.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **settlement_channel = platform** (matches this application).  
   - **Confirmed Rule**: Required when `settlement_channel` is "platform".

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **data_access = personal** (matches this application).  
   - **Confirmed Rule**: Required when `data_access` is "personal".

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward=1).  
   - **Attribute Dependency**: **onsite_service = true** (matches this application).  
   - **Confirmed Rule**: Required when `onsite_service` is "true".

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes**:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Check Applicability**:  
   - **Check D**: If `settlement_channel = platform` → apply.  
   - **Check E**: If `data_access = personal` → apply.  
   - **Check F**: If `onsite_service = true` → apply.  
   - **Check C**: If `settlement_channel = direct` → apply (untested in this case).  
   - **Check A/B**: Tentative rules based on this case (A: `onsite_service = true`; B: unknown).  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A's identity mismatch in R09).  

---

#### **Unresolved Cases**
- **Check A/B**: No definitive attribute rules from this single example.  
- **Check C**: Not tested here; requires a "direct" settlement_channel to confirm.  
- **Check B**: No clear attribute dependency; may require further data.  

**Note**: These rules are provisional and derived from a single trajectory. Repeated observations or additional data are needed to confirm or refine them.
