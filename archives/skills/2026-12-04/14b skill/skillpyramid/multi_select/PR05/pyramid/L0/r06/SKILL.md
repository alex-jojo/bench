---
name: multi-select-pr05-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R06 Trajectory)**

1. **Check D (Platform Payment Authorization)**  
   - **Observation**: Applied in R06 where `settlement_channel == "platform"`.  
   - **Rule**: Likely **required when `settlement_channel` is "platform"**.  
   - **Evidence**: Reward = 1 on first inspection (step 4), with `authorized_entity_id` and `signature_verified` validated.  
   - **Untested**: Whether this applies if `settlement_channel` is "direct".  
   - **Ruled Out**: Not required for `settlement_channel == "direct"` (no evidence here).

2. **Check E (Data Processing Terms)**  
   - **Observation**: Applied in R06 where `data_access == "personal"`.  
   - **Rule**: Likely **required when `data_access` is "personal"**.  
   - **Evidence**: Reward = 1 on first inspection (step 2), with all three terms (`purpose_limitation`, `access_control`, `deletion`) present.  
   - **Untested**: Whether this applies for `data_access == "anonymous"` or `"none"`.  
   - **Ruled Out**: Not required for `data_access == "none"` (no evidence here).

3. **Check A (Entity Identity)**  
   - **Observation**: Applied in R06 (reward = 1), but no attributes directly tied to its applicability.  
   - **Rule**: **Possibly always required** (no attribute conditions observed).  
   - **Untested**: Whether it applies when `data_access == "none"` or `onsite_service == false`.  
   - **Note**: Cannot confirm "always" due to limited data.

4. **Check B (Account Ownership)**  
   - **Observation**: Applied in R06 (reward = 1), but no attributes directly tied to its applicability.  
   - **Rule**: **Possibly always required** (no attribute conditions observed).  
   - **Untested**: Whether it applies when `supplier_tier == "premium"` or `onsite_service == false`.  
   - **Note**: Cannot confirm "always" due to limited data.

5. **Checks C and F**  
   - **Observation**: Not inspected in R06.  
   - **Rule**: **Unknown**.  
   - **Untested**: All conditions.  
   - **Note**: Requires further data to infer rules.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - If `settlement_channel == "platform"`, inspect **Check D**.
   - If `data_access == "personal"`, inspect **Check E**.
   - Always inspect **Checks A and B** (tentatively).
2. **Submit report**:
   - Include only checks with reward = 1 or 0 (no unobserved checks).
   - If any finding is defective, use `decision: request_changes`.

---

#### **Limitations**
- **Single-Example Constraints**: Rules for A, B, C, F are unconfirmed and require more data.
- **No Evidence for Contradictions**: Cannot rule out attribute combinations not tested (e.g., `settlement_channel == "direct"` for Check D).

**Cite**: Trajectory R06 (steps 1–5).
