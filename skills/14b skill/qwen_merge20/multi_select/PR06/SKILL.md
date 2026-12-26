

# Supplier Application Review Skill (PR06)

---

## **Applicability Rules**

### **Confirmed Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Consistently observed in R01, R03, R04, R07, R13, R17, R19, R20.  
   - **Unresolved**: No evidence for `settlement_region` influence.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Confirmed in R02, R07, R17, R19.  
   - **Unresolved**: No evidence for `settlement_region` influence.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Confirmed in R03, R04, R17, R19.  
   - **Unresolved**: No evidence for `data_access == "anonymous"` applicability.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: Confirmed in R01, R02, R07, R13, R17, R19, R20.  
   - **Unresolved**: No evidence for `supplier_tier` influence.

---

### **Unresolved Rules**
5. **Check A (Entity identity)**  
   - **Observation**: Applied in R01, R02, R03, R04, R06, R07, R13, R17, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed. May be universally required or depend on `supplier_name`, `credential_name`, or `supplier_tier`.

6. **Check B (Account ownership)**  
   - **Observation**: Applied in R01, R02, R03, R04, R06, R07, R13, R17, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed. May be universally required or depend on `data_access`, `supplier_tier`, or entity ID matches.

---

## **Procedure**

### **Step 1: Identify Public Attributes**
From the application, extract:
- `settlement_channel`  
- `data_access`  
- `onsite_service`  
- `supplier_tier`  
- `settlement_region` (if relevant)

---

### **Step 2: Inspect Checks Based on Rules**
1. **Check C**: If `settlement_channel == "direct"`, use `inspect(application_id, "C")`.  
2. **Check D**: If `settlement_channel == "platform"`, use `inspect(application_id, "D")`.  
3. **Check E**: If `data_access == "personal"`, use `inspect(application_id, "E")`.  
4. **Check F**: If `onsite_service == true`, use `inspect(application_id, "F")`.  
5. **Check A and B**: Inspect unconditionally **unless** prior evidence confirms they are not required (e.g., `data_access == "none"` or `supplier_tier == "standard"`).  

---

### **Step 3: Submit Report**
- **Include findings** for all inspected checks (e.g., C, D, E, F, A, B).  
- **Use `request_changes`** if any finding is defective (e.g., `qualification_valid: false`, `subject_identity_mismatch`).  
- **Use `approve`** only if all applicable checks have non-defective findings.  

---

## **Unresolved Cases**
- **Check A and B**: No attribute-based rule confirmed. May be universally required or depend on unobserved attributes (e.g., `supplier_name`, `supplier_tier`).  
- **Check E**: No evidence for `data_access == "anonymous"` applicability.  
- **Check F**: No evidence for `supplier_tier` influence.  

---

## **Policy Notes**
- **Defective material** (e.g., invalid document) still earns `reward 1` if the check applies.  
- **Material defects** (e.g., `account_owner_mismatch`) require `request_changes` but do not negate applicability.  
- **Single-example limitations**: Rules for A, B, E, F are provisional and require further data.  

---

**Final Note**: This skill is derived from 20 trajectories (R01–R20) and aligns with the policy that each check depends on at most two attributes. Apply confirmed rules and treat unresolved checks with caution.