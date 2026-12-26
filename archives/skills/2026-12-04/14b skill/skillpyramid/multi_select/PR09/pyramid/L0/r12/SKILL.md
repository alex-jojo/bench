---
name: multi-select-pr09-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R12**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - *Observation*: Applied and rewarded (1) in this case. No attributes directly correlate, but the check was included in the report.

2. **Check B (Account ownership)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: `data_access` was "personal", and the check was rewarded (1). The account owner’s entity ID matched the applicant’s, but the reward indicates applicability, not material validity.

3. **Check C (Direct settlement documents)**  
   - **Not required when `settlement_channel` is "direct"**.  
   - *Observation*: `settlement_channel` was "direct", and the check was not rewarded (0). This suggests it is inapplicable under this condition. No other attributes (e.g., `settlement_region`) were tested.

4. **Check D (Platform payment authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - *Observation*: `settlement_channel` was "direct", and the check was not rewarded (0). No evidence of applicability in this case.

5. **Check E (Data processing terms)**  
   - **Required when `data_access` is "personal"**.  
   - *Observation*: `data_access` was "personal", and the check was rewarded (1). All required terms were present in the material.

6. **Check F (Onsite staff credentials)**  
   - **Required when `onsite_service` is `true`**.  
   - *Observation*: `onsite_service` was `true`, and the check was rewarded (1). The staff credential was valid.

---

#### **Unresolved Cases**
- **Check C**: The trajectory does not test `settlement_channel` = "platform", so its applicability under that condition is unknown.
- **Check D**: Only tested when `settlement_channel` was "direct". No data exists for "platform".
- **Check A**: No attributes are explicitly tied to its applicability. Further data is needed to confirm if it is always required.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - If `data_access` is "personal", inspect **B** and **E**.
   - If `onsite_service` is `true`, inspect **F**.
   - If `settlement_channel` is "direct", skip **D** and **C**.
   - Always inspect **A**.

2. **Include only applicable checks in the report**:
   - Use the first successful inspection’s `reward` to determine applicability (1 = applicable, 0 = not applicable).
   - Do not include checks with `reward` = 0 unless confirmed by additional data.

3. **Decision**:
   - If all applicable checks are "consistent", submit **approve**.
   - If any applicable check is "defective", submit **request_changes**.

---

#### **Citations**
- **Check A**: Step 4, reward = 1 (trajectory R12).
- **Check B**: Step 6, reward = 1 (trajectory R12).
- **Check C**: Step 5, reward = 0 (trajectory R12).
- **Check D**: Step 2, reward = 0 (trajectory R12).
- **Check E**: Step 1, reward = 1 (trajectory R12).
- **Check F**: Step 3, reward = 1 (trajectory R12).

**Note**: The report in R12 included **Check D** despite its reward = 0. This may indicate an error in the example, as the policy requires only applicable checks to be included. Further data is needed to resolve this discrepancy.
