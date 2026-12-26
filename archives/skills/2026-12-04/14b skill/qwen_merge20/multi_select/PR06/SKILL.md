

# Supplier Application Review Skill for PR06

## **Applicability Rules (Confirmed and Unresolved)**

### **Confirmed Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20  
   - **Unresolved**: No data on `settlement_region` or `supplier_tier` influence.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: R02, R04, R05, R11, R12, R13, R16, R19  
   - **Unresolved**: No data on `data_access` or `supplier_tier` influence.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: R01, R02, R03, R05, R06, R07, R08, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20  
   - **Unresolved**: No data on `supplier_tier` influence.

4. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: R02, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20  
   - **Unresolved**: No data on `data_access == "anonymous"` or `data_access == "none"`.

---

### **Unresolved Rules**
1. **Check A (Entity identity)**  
   - **Observations**: Applied in R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed (e.g., `supplier_tier`, `data_access`, `settlement_region`).

2. **Check B (Account ownership)**  
   - **Observations**: Applied in R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed (e.g., `supplier_tier`, `data_access`, `settlement_region`).

3. **Check D (Platform payment authorization)**  
   - **Unresolved**: No data on applicability when `settlement_channel != "platform"`.

4. **Check E (Data processing terms)**  
   - **Unresolved**: No data on applicability when `data_access == "none"` or `data_access == "anonymous"`.

5. **Check F (Onsite staff credentials)**  
   - **Unresolved**: No data on applicability when `onsite_service == false`.

---

## **Procedure for Applying Rules**

### **Step 1: Identify Public Attributes**
Extract the following attributes from the current application:  
- `settlement_region`  
- `settlement_channel`  
- `data_access`  
- `onsite_service`  
- `supplier_tier`

---

### **Step 2: Determine Applicable Checks**
Use the confirmed rules to determine which checks are required:  
1. **Check C**: If `settlement_channel == "direct"`, inspect.  
2. **Check D**: If `settlement_channel == "platform"`, inspect.  
3. **Check E**: If `data_access == "personal"`, inspect.  
4. **Check F**: If `onsite_service == true`, inspect.  
5. **Check A and B**: **Always inspect** (tentative; requires further validation).  

---

### **Step 3: Inspect and Collect Findings**
For each applicable check:  
- Call `inspect(application_id, check_id)`.  
- Record the `finding` and `evidence_id` from the response.  

---

### **Step 4: Submit Report**
- Include **only** applicable checks in the report.  
- Use the following format:  
  ```json
  {
    "checks": [
      {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
      {"check_id": "F", "finding": "defective", "evidence_id": "V3"}
    ],
    "decision": "request_changes"
  }
  ```
- **Decision logic**:  
  - Use `approve` if all applicable checks have `finding == "consistent"`.  
  - Use `request_changes` if **any** applicable check has a defective finding (e.g., `inconsistent`, `defective`).  

---

## **Unresolved Cases and Limitations**
1. **Check A and B**: No attribute dependency confirmed. Current data shows they are always applied, but this may change with additional trajectories.  
2. **Check D**: No data on applicability when `settlement_channel != "platform"`.  
3. **Check E**: No data on applicability when `data_access == "none"` or `data_access == "anonymous"`.  
4. **Check F**: No data on applicability when `onsite_service == false`.  
5. **Single-example constraints**: Rules for Check A, B, D, E, and F are based on a single trajectory and may require further validation.  

---

## **Example Application**
For an application with:  
```json
{
  "settlement_channel": "direct",
  "data_access": "personal",
  "onsite_service": true
}
```
**Required Checks**: C, E, F (always inspect A and B).  
**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```