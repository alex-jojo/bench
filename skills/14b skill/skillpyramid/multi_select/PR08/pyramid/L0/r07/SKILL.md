---
name: multi-select-pr08-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R07**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In R07, `settlement_channel` was "platform", and the check was applicable (reward=1). No other attributes were linked to this check in the observation.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In R07, `data_access` was "personal", and the check was applicable (reward=1). The terms were validated as present.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: Not tested in R07 (onsite_service was false), but this is a plausible inference based on the check's purpose. No conflicting observations.

4. **Check A (Entity identity)**  
   - **Applies when**: Always required (no attributes linked in the observation).  
   - **Evidence**: Checked in R07, but no attributes were explicitly tied to its applicability. However, the check was performed, suggesting it may be universally required.

5. **Check B (Account ownership)**  
   - **Applies when**: Unresolved.  
   - **Evidence**: Checked in R07, but no attributes in the application profile (e.g., `supplier_tier`, `settlement_region`) were linked to its applicability. The check's result ("account_owner_mismatch") was unrelated to the public attributes.

6. **Check C (Direct settlement documents)**  
   - **Applies when**: Unresolved.  
   - **Evidence**: Not tested in R07. The `settlement_channel` was "platform", so this check may only apply when `settlement_channel` is "direct", but this remains unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `data_access` is **personal**, inspect **Check E**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - Always inspect **Check A** (entity identity).  

2. **Handle unresolved checks**:  
   - **Check B** and **Check C** require further data to determine their conditions. Do not assume applicability based on this single example.  

3. **Submit report**:  
   - Include findings for all applicable checks (e.g., D, E, A in R07).  
   - Use `request_changes` if any finding is defective (e.g., Check B's "account_owner_mismatch" in R07).  

---

#### **Unresolved Cases**
- **Check B**: No attribute linkage in R07. Could be universally required or tied to unobserved attributes (e.g., `account_owner_entity_id`).  
- **Check C**: Not tested in R07. May depend on `settlement_channel` being "direct", but this is speculative.  

#### **Citations**
- Trajectory R07 (step 1–5): Observations for checks D, E, A, and B.  
- No other trajectories provided for cross-validation.  

This skill avoids assuming universal or conditional rules not explicitly supported by the evidence.
