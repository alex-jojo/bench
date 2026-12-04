---
name: multi-select-pr10-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules for Each Check**  
Based on the observations from trajectory **R02** (application **P1**), the following rules are inferred for each check. These rules are grounded in the attributes of the application and the first successful inspection outcomes. Unresolved cases are explicitly noted.

---

#### **Check A: Entity identity**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: No clear dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). The check passed due to matching names (material fact), but the policy specifies checks depend **only on public attributes**.  
- **Conclusion**: **Unresolved**. Cannot determine applicability rules from this data alone. Requires further examples to identify attribute dependencies.

---

#### **Check B: Account ownership**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: `supplier_tier` = **premium**.  
- **Conclusion**: **Required when `supplier_tier` is premium**.  
- **Evidence**: Trajectory R02, step 3.

---

#### **Check C: Direct settlement documents**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `settlement_channel` = **direct**.  
- **Conclusion**: **Not required when `settlement_channel` is direct**.  
- **Evidence**: Trajectory R02, step 2.  
- **Untested Possibility**: May be required if `settlement_channel` is **platform** (not confirmed here).

---

#### **Check D: Platform payment authorization**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `settlement_channel` = **direct**.  
- **Conclusion**: **Not required when `settlement_channel` is direct**.  
- **Evidence**: Trajectory R02, step 4.  
- **Untested Possibility**: May be required if `settlement_channel` is **platform** (not confirmed here).

---

#### **Check E: Data processing terms**  
- **Observation**: Reward = 1 (applies).  
- **Attributes**: `data_access` = **personal**.  
- **Conclusion**: **Required when `data_access` is personal**.  
- **Evidence**: Trajectory R02, step 1.

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Reward = 0 (does not apply).  
- **Attributes**: `onsite_service` = **false**.  
- **Conclusion**: **Not required when `onsite_service` is false**.  
- **Evidence**: Trajectory R02, step 6.  
- **Untested Possibility**: May be required if `onsite_service` is **true** (not confirmed here).

---

### **Procedure for Applying Rules**  
1. **Review Application Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply Rules**:  
   - **Check B**: Include if `supplier_tier` is **premium**.  
   - **Check C**: Include if `settlement_channel` is **platform**.  
   - **Check D**: Include if `settlement_channel` is **platform**.  
   - **Check E**: Include if `data_access` is **personal**.  
   - **Check F**: Include if `onsite_service` is **true**.  
   - **Check A**: **Unresolved**; defer to further examples or default inclusion.  
3. **Inspect and Report**: For each applicable check, call `inspect` to gather findings and evidence. Submit a report with only applicable checks, their findings, and evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks are **consistent**; use `request_changes` if any finding is **defective**.

---

### **Unresolved Cases**  
- **Check A**: No attribute dependency identified. Requires additional data to resolve.  
- **Check C and D**: Untested for `settlement_channel` = **platform**.  
- **Check F**: Untested for `onsite_service` = **true**.  

This skill is provisional and must be validated with further examples.
