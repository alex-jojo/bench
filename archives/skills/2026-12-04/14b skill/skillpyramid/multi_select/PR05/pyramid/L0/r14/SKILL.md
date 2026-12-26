---
name: multi-select-pr05-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)

1. **Check A (Entity identity)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No evidence to confirm dependency on attributes; requires further testing.

2. **Check B (Account ownership)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No evidence to confirm dependency on attributes; requires further testing.

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R14, step 2 (reward 1 for `settlement_channel: direct`).

4. **Check D (Platform payment authorization)**  
   - **Observations**: Inspected (reward 0).  
   - **Rule**: **Inapplicable if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R14, step 3 (reward 0 for `settlement_channel: direct`).  
   - **Untested Possibility**: May be required if `settlement_channel` is `platform`.

5. **Check E (Data processing terms)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `data_access` is `personal` or `anonymous`**.  
   - **Evidence**: Trajectory R14, step 6 (reward 1 for `data_access: personal`).

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Applied and passed (reward 1).  
   - **Rule**: **Required if `onsite_service` is `true`**.  
   - **Evidence**: Trajectory R14, step 1 (reward 1 for `onsite_service: true`).

---

#### Procedure for Applying Rules

1. **Check Attributes**:  
   - For the current application, evaluate:  
     - `settlement_channel` (direct/platform)  
     - `data_access` (personal/anonymous/none)  
     - `onsite_service` (true/false)  

2. **Select Applicable Checks**:  
   - **Always required**: A, B (tentative; needs validation).  
   - **Conditional**:  
     - C if `settlement_channel: direct`  
     - D if `settlement_channel: platform`  
     - E if `data_access: personal` or `anonymous`  
     - F if `onsite_service: true`  

3. **Inspect and Submit**:  
   - Use `inspect()` for each applicable check.  
   - Submit report with findings and evidence IDs.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective finding is observed.  

---

#### Notes on Unresolved Cases  
- **Checks A and B**: No attribute dependency observed in this trajectory. Further data is needed to confirm if they are always required or conditional.  
- **Check D**: Not tested in this trajectory (reward 0 for `settlement_channel: direct`). Requires testing on a `platform` settlement to confirm applicability.  
- **Single Example Limitation**: No definitive "always" or "never" rules can be established from this trajectory alone.  

--- 

**Cited Trajectory**: R14 (steps 1–7).  
**Unresolved Conditions**: A, B, D (requires additional testing).
