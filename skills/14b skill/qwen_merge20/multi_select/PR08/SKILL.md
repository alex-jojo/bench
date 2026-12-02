

# Supplier Application Review Skill for PR08

## Applicability Rules (Confirmed by Observations)

### **Conditional Checks**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: R01, R02, R03, R05, R08, R19, R20 (reward 1 when `settlement_channel` is direct).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: R02, R05, R08, R19, R20 (reward 1 when `settlement_channel` is platform).

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., "personal" or "anonymous")  
   - **Evidence**: R02, R05, R08, R12, R19, R20 (reward 1 when `data_access` is non-"none").

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: R01, R02, R05, R19, R20 (reward 1 when `onsite_service` is true).

---

### **Unresolved Checks**
5. **Check A (Entity identity)**  
   - **Observation**: Applied in R01, R02, R05, R06, R07, R19, R20 regardless of attributes.  
   - **Unresolved**: No attribute dependency confirmed. Tentatively **always required** but requires further validation.

6. **Check B (Account ownership)**  
   - **Observation**: Applied in R01, R02, R05, R06, R07, R18, R19, R20 regardless of attributes.  
   - **Unresolved**: No attribute dependency confirmed. Tentatively **always required** but requires further validation.

7. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not tested for `settlement_channel == "direct"` (no evidence of inapplicability in this case).

8. **Check F (Onsite staff credentials)**  
   - **Unresolved**: Not tested for `onsite_service == false` (no evidence of inapplicability in this case).

---

## Procedure for Applying Rules

### **Step 1: Identify Attributes**
From the application, extract the following public attributes:
- `settlement_region`
- `settlement_channel`
- `data_access`
- `onsite_service`
- `supplier_tier`

---

### **Step 2: Select Applicable Checks**
Based on confirmed rules:
- **Always inspect**:  
  - **Check A** and **Check B** (tentatively always required).  
- **Conditionally inspect**:  
  - **Check C** if `settlement_channel == "direct"`.  
  - **Check D** if `settlement_channel == "platform"`.  
  - **Check E** if `data_access != "none"`.  
  - **Check F** if `onsite_service == true`.

---

### **Step 3: Inspect Checks**
Use the `inspect(application_id, check_id)` tool for each applicable check. Collect:
- `finding` (e.g., "consistent", "defective").
- `evidence_id` from the inspection result.

---

### **Step 4: Submit Report**
Use `submit_report(application_id, report)` with:
- **Checks**: Include all applicable checks with their findings and evidence IDs.
- **Decision**:  
  - `approve` if all applicable checks are "consistent".  
  - `request_changes` if any applicable check is "defective".

---

## Key Citations
- **Check C**: R01 (step 3), R02 (step 6), R03 (step 3), R05 (step 6), R08 (step 1), R19 (step 1), R20 (step 3).  
- **Check D**: R02 (step 5), R05 (step 1), R08 (step 2), R19 (step 6), R20 (step 4).  
- **Check E**: R02 (step 6), R05 (step 6), R08 (step 3), R12 (step 3), R19 (step 2), R20 (step 5).  
- **Check F**: R01 (step 1), R02 (step 6), R05 (step 6), R19 (step 3), R20 (step 6).  
- **Check A/B**: R01 (step 1), R02 (step 2), R05 (step 1), R06 (step 1), R07 (step 2), R18 (step 1), R19 (step 1), R20 (step 1).

---

## Notes
- **Unresolved Cases**:  
  - Check A and B may be always required but require further validation.  
  - Check D and F are untested for `settlement_channel == "direct"` and `onsite_service == false`, respectively.  
- **Single-Example Limitation**: Rules are provisional and require validation across multiple applications.  
- **Budget**: Use 12 tool calls (including inspection and submission). Prioritize checks with confirmed conditions first.