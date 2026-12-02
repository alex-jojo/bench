

# Supplier Application Review Skill (PR07)

## **Applicability Rules**  
Each check applies based on the following conditions, derived from multiple trajectories:

### **Confirmed Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: R01, R02, R03, R18, R20 confirm this rule.  
   - **Unresolved**: No evidence for `settlement_channel == "platform"` (assumed inapplicable).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: R01, R02, R03, R15, R18, R20 confirm this rule.  
   - **Unresolved**: No evidence for `settlement_channel == "direct"` (assumed inapplicable).

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"` or `"anonymous"`  
   - **Evidence**: R01, R02, R03, R05, R15, R18, R19, R20 confirm this rule.  
   - **Unresolved**: No evidence for `data_access == "none"` (assumed inapplicable).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: R01, R02, R03, R05, R15, R18, R19, R20 confirm this rule.  
   - **Unresolved**: No evidence for `onsite_service == false` (assumed inapplicable).

---

### **Unresolved Rules**
1. **Check A (Entity identity)**  
   - **Observations**: Applied in R01 (supplier_tier: premium), R10 (supplier_tier: standard), and R19 (no attribute link).  
   - **Unresolved**: No clear attribute dependency. May be **always required** or depend on `supplier_tier` or `data_access` (requires further data).

2. **Check B (Account ownership)**  
   - **Observations**: Applied in R03 (settlement_channel: direct), R16 (supplier_tier: premium), and R19 (no attribute link).  
   - **Unresolved**: No clear attribute dependency. May be **always required** or depend on `supplier_tier` or `data_access` (requires further data).

---

## **Procedure for Applying Rules**

### **Step 1: Identify Public Attributes**  
Extract the following from the application:  
- `settlement_region`  
- `settlement_channel`  
- `data_access`  
- `onsite_service`  
- `supplier_tier`

### **Step 2: Select Applicable Checks**  
- **Always inspect**:  
  - **Check A** and **Check B** (unresolved, but applied in multiple trajectories).  
- **Conditional checks**:  
  - **Check C**: If `settlement_channel == "direct"`.  
  - **Check D**: If `settlement_channel == "platform"`.  
  - **Check E**: If `data_access == "personal"` or `"anonymous"`.  
  - **Check F**: If `onsite_service == true`.

### **Step 3: Inspect and Collect Evidence**  
Use `inspect(application_id, check_id)` for each applicable check. Record:  
- `finding` (e.g., "consistent", "defective")  
- `evidence_id` (from the inspection result)

### **Step 4: Submit Report**  
Use `submit_report(application_id, report)` with:  
- **Checks array**: Include only checks with confirmed or observed applicability (e.g., A, B, C, D, E, F).  
- **Decision**:  
  - `approve` if all applicable checks are `consistent`.  
  - `request_changes` if any finding is `defective`.  

---

## **Unresolved Cases**  
1. **Check A and B**: No attribute dependency confirmed. Requires further data to determine if they are always required or conditional on `supplier_tier` or `data_access`.  
2. **Check C and D**: No evidence for `settlement_channel == "platform"` (C) or `settlement_channel == "direct"` (D). Assumed inapplicable for these values.  
3. **Check E**: No evidence for `data_access == "none"` (assumed inapplicable).  
4. **Check F**: No evidence for `onsite_service == false` (assumed inapplicable).  

---

## **Example Report**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "direct_settlement_material_invalid", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```

**Note**: Only checks applicable to the application’s attributes are included. If any finding is defective (e.g., C in the example), the decision is `request_changes`.  

---

## **Citations**  
- **Confirmed Rules**: R01, R02, R03, R15, R18, R20.  
- **Unresolved Cases**: R01, R10, R16, R19.  

This skill is **provisional** and requires validation with additional trajectories to resolve unresolved cases.