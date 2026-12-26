---
name: multi-select-pr12-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R20)**

| Check ID | Applicability Conditions | Observations from R20 | Reward | Notes |
|----------|--------------------------|-----------------------|--------|-------|
| **A** (Entity identity) | **supplier_name == credential_name** | `supplier_name: "S1"`, `credential_name: "S1"` | ✅ 1 | **Applies** when names match. Single example; requires validation. |
| **B** (Account ownership) | **settlement_region == "domestic"** **and** `applicant_entity_id == account_owner_entity_id` | `settlement_region: "domestic"`, `applicant_entity_id: "U1"`, `account_owner_entity_id: "U1"` | ✅ 1 | **Applies** when domestic and entity IDs match. |
| **C** (Direct settlement documents) | **settlement_channel == "direct"** | `settlement_channel: "platform"` | ❌ 0 | **Does not apply** for platform settlements. |
| **D** (Platform payment authorization) | **settlement_channel == "platform"** | `settlement_channel: "platform"` | ✅ 1 | **Applies** for platform settlements. |
| **E** (Data processing terms) | **data_access != "none"** (i.e., "anonymous" or "personal") | `data_access: "anonymous"`, terms present | ✅ 1 | **Applies** when data access is non-none. |
| **F** (Onsite staff credentials) | **onsite_service == true** | `onsite_service: false` | ❌ 0 | **Does not apply** when onsite service is false. |

---

#### **Key Inferences**
1. **Check D** is **required** if `settlement_channel == "platform"` (as in R20).  
2. **Check C** is **not required** if `settlement_channel == "platform"` (since it applies only to direct settlements).  
3. **Check E** is **required** when `data_access` is **non-none** (e.g., "anonymous" or "personal").  
4. **Check B** is **required** when `settlement_region == "domestic"` and entity IDs match.  
5. **Check A** is **required** when `supplier_name == credential_name`.  
6. **Check F** is **required** only if `onsite_service == true`.  

---

#### **Unresolved Cases**
- **Check A**: A single match (R20) does not confirm a general rule. Could be always required or conditional.  
- **Check B**: No evidence for `settlement_region == "overseas"` or mismatched entity IDs.  
- **Check E**: No evidence for `data_access == "personal"` to confirm if it triggers the same rule.  

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the above conditions.  
2. **Include in the report** only checks with **reward == 1** (applies) or **defective findings**.  
3. **Submit** with `decision: "approve"` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Example Application**
For an application with:  
- `settlement_channel: "platform"` → **Check D** applies.  
- `data_access: "anonymous"` → **Check E** applies.  
- `onsite_service: false` → **Check F** does not apply.  

**Report** would include checks D and E (if consistent), and exclude F.  

---

**Caveat**: These rules are provisional and derived from a single trajectory (R20). Additional data is needed to confirm general applicability.
