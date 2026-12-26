---
name: multi-select-pr06-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R04)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R04, `settlement_channel` was "direct", and the check returned reward `1`.  
   - **Evidence**: Trajectory R04, step 4: `settlement_channel: direct` → check C applied.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R04, `data_access` was "personal", and the check returned reward `1`.  
   - **Evidence**: Trajectory R04, step 3: `data_access: personal` → check E applied.

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R04, `settlement_channel` was "direct", and the check returned reward `0`.  
   - **Evidence**: Trajectory R04, step 6: `settlement_channel: direct` → check D did not apply.

4. **Check F (Onsite staff credentials)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, `onsite_service` was `true`, but the check returned reward `0`.  
     - **Possibility 1**: May apply if `onsite_service == true AND supplier_tier == "premium"` (untested).  
     - **Possibility 2**: May not apply if `supplier_tier == "standard"` (as in R04).  
   - **Evidence**: Trajectory R04, step 1: `onsite_service: true`, `supplier_tier: standard` → check F did not apply.

5. **Check A (Entity identity)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, check A returned reward `1`, but no attributes directly linked (e.g., `supplier_name` matched credential, but this is material, not attributes).  
     - **Possibility**: May apply if `data_access == "personal"` or `onsite_service == true` (untested).  
   - **Evidence**: Trajectory R04, step 5: check A applied, but attributes alone cannot confirm a rule.

6. **Check B (Account ownership)**  
   - **Unresolved condition**:  
     - **Observation**: In R04, check B returned reward `1`, but no attributes clearly linked (e.g., `applicant_entity_id` matched `account_owner_entity_id`, which is material).  
     - **Possibility**: May apply if `supplier_tier == "premium"` or `data_access == "personal"` (untested).  
   - **Evidence**: Trajectory R04, step 2: check B applied, but attributes alone cannot confirm a rule.

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply checks based on inferred rules**:  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check E**: If `data_access == "personal"`, inspect.  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check F**: If `onsite_service == true AND supplier_tier == "premium"`, inspect (untested; may require further validation).  
   - **Check A and B**: No clear attribute-based rule yet; may require additional data or material checks.

3. **Submit report**:  
   - Include only checks that applied (e.g., C, E in R04).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a defective finding, decide `request_changes`; otherwise, `approve`.

---

#### **Unresolved Cases**  
- **Check A and B**: No attribute-based rule confirmed; require more examples.  
- **Check F**: Unclear if `supplier_tier` or other attributes influence applicability.  

**Cite**: Trajectory R04 (steps 1–7) for observed conditions and rewards.
