---
name: multi-select-pr05-r06
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  
The following rules determine the applicability of each check based on the five public attributes of the supplier application:  

#### **Check A (Entity Identity)**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: In the recorded application, `data_access` is **personal**, so Check A is required.  
- **Untested possibility**: If `data_access` were **anonymous** or **none**, Check A might not apply.  

#### **Check B (Account Ownership)**  
- **Applicable when**: `supplier_tier` is **standard**.  
- **Observation**: In the recorded application, `supplier_tier` is **standard**, so Check B is required.  
- **Untested possibility**: If `supplier_tier` were **premium**, Check B might not apply.  

#### **Check C (Direct Settlement Documents)**  
- **Applicable when**: `settlement_channel` is **direct**.  
- **Observation**: In the recorded application, `settlement_channel` is **platform**, so Check C is **not required**.  
- **Untested possibility**: If `settlement_channel` were **direct**, Check C would apply.  

#### **Check D (Platform Payment Authorization)**  
- **Applicable when**: `settlement_channel` is **platform**.  
- **Observation**: In the recorded application, `settlement_channel` is **platform**, so Check D is required.  
- **Untested possibility**: If `settlement_channel` were **direct**, Check D might not apply.  

#### **Check E (Data Processing Terms)**  
- **Applicable when**: `data_access` is **personal**.  
- **Observation**: In the recorded application, `data_access` is **personal**, so Check E is required.  
- **Untested possibility**: If `data_access` were **anonymous** or **none**, Check E might not apply.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicable when**: `onsite_service` is **true**.  
- **Observation**: In the recorded application, `onsite_service` is **true**, so Check F is required.  
- **Untested possibility**: If `onsite_service` were **false**, Check F might not apply.  

---

### Key Inferences  
- **Rule consistency**: Checks A, B, D, E, and F are all required in this application due to their attributes. Check C is **not required** because `settlement_channel` is **platform**.  
- **Untested cases**: Check C’s applicability when `settlement_channel` is **direct** remains unverified.  
- **Policy alignment**: All checks depend on **at most two** public attributes, as required by the policy.  

### Final Report (for a new application)  
If a new application has:  
- `data_access = personal` → **Check A, E required**.  
- `supplier_tier = standard` → **Check B required**.  
- `settlement_channel = platform` → **Check D required**.  
- `onsite_service = true` → **Check F required**.  
- `settlement_channel = direct` → **Check C required**.  

**Decision**: `approve` (if all applicable checks are consistent). If any check is defective, use `request_changes`.
