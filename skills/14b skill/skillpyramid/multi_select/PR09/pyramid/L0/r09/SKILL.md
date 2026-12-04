---
name: multi-select-pr09-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Established by Observations**
1. **Check C (Direct settlement documents)** applies when **`settlement_channel` is "direct"**.  
   - **Evidence**: In trajectory R09, `settlement_channel` was "direct", and Check C was required (reward=1). The finding was defective ("direct_settlement_material_invalid"), but the reward confirms applicability.  
   - **Observation**: No evidence rules out Check C for other settlement_channel values (e.g., "platform").  

2. **Check F (Onsite staff credentials)** applies when **`onsite_service` is true**.  
   - **Evidence**: In trajectory R09, `onsite_service` was true, and Check F was required (reward=1).  
   - **Observation**: No evidence rules out Check F for `onsite_service` false.  

3. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - **Observation**: Both checks were required in R09 (reward=1), but their applicability is **untested** for other attribute combinations. No public attributes (e.g., `supplier_tier`, `data_access`) were linked to their conditions in this case.  

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**: Not inspected in R09.  
  - **Possibility**: May apply when `settlement_channel` is "platform" (contrary to Check C's condition).  
  - **Unresolved**: No data confirms or rules out this hypothesis.  

- **Check E (Data processing terms)**: Not inspected in R09.  
  - **Possibility**: May apply when `data_access` is "personal" (contrary to the current "anonymous" value).  
  - **Unresolved**: No data confirms or rules out this hypothesis.  

#### **Unruled-Out Cases**
- **Check A/B**: No evidence confirms they are required only under specific attribute conditions (e.g., `supplier_tier` = "premium").  
- **Check C**: No evidence confirms it is **never** required for `settlement_channel` = "platform".  
- **Check D/E**: No evidence confirms their conditions or inapplicability.  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is "direct", inspect Check C.  
   - If `onsite_service` is true, inspect Check F.  
   - For other checks (A, B, D, E), no attribute-based rules are confirmed; inspect if required by policy or material defects.  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks (e.g., Check C and F in R09).  
   - Use `request_changes` if any finding is defective (e.g., Check C's "direct_settlement_material_invalid").  

#### **Caveats**
- A single trajectory cannot establish "always" or "never" rules.  
- Uninspected checks (e.g., D, E) remain unproven and should not be assumed inapplicable.  

**Trajectory Reference**: R09 (steps 1–5).
