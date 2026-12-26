---
name: multi-select-pr07-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`reward=1`).  
   - **Possible Condition**: Always required (no attributes explicitly tied in this example).  
   - **Unresolved**: No attributes explicitly linked; further data needed to confirm dependency.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required when `data_access` is **not** `none` (here: `anonymous`).  
   - **Unresolved**: Need more examples to confirm if `data_access` is the sole trigger.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Did **not** apply (`reward=0`).  
   - **Possible Condition**: Required **only when** `settlement_channel` is `direct` (here: `platform`).  
   - **Unresolved**: Confirm with other cases where `settlement_channel=direct`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required **only when** `settlement_channel` is `platform` (here: `platform`).  
   - **Unresolved**: Confirm if this rule holds universally.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (`reward=1`).  
   - **Possible Condition**: Required when `data_access` is **not** `none` (here: `anonymous`).  
   - **Unresolved**: Need to test cases with `data_access=personal` or `none`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Did **not** apply (`reward=0`).  
   - **Possible Condition**: Required **only when** `onsite_service` is `true` (here: `false`).  
   - **Unresolved**: Confirm with cases where `onsite_service=true`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on the inferred conditions:  
   - **Always inspect**: A, B, D, E (tentative).  
   - **Conditional**: C (if `settlement_channel=direct`), F (if `onsite_service=true`).  

2. **Report only applicable checks** with their findings and evidence IDs.  
3. **Decision**:  
   - **Approve** if all applicable checks are `consistent`.  
   - **Request changes** if any applicable check is `defective`.  

---

#### **Key Evidence from R09**
- **Check D** was required because `settlement_channel=platform`.  
- **Check F** was not required because `onsite_service=false`.  
- **Check C** was not required because `settlement_channel=platform`.  
- **Check B** and **E** were required because `data_access=anonymous`.  

---

#### **Unresolved Cases**
- **Check A**: No attributes linked; may be always required.  
- **Check E**: Confirm if `data_access=personal` or `none` affects applicability.  
- **Check B**: Confirm if `data_access=none` excludes this check.  

**Note**: These rules are provisional and require validation with additional trajectories.
