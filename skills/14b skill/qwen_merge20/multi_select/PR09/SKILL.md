

# Supplier Application Review Skill

## **Applicability Rules**

### **Check A (Entity identity)**
- **Applies when**: Always required (no attribute dependency confirmed).  
- **Unresolved**: No evidence to confirm dependency on attributes like `supplier_tier` or `data_access`.  

### **Check B (Account ownership)**
- **Applies when**: Always required (no attribute dependency confirmed).  
- **Unresolved**: No evidence to confirm dependency on attributes like `supplier_tier` or `data_access`.  

### **Check C (Direct settlement documents)**
- **Applies when**: `settlement_channel == "direct"`.  
- **Unresolved**: No evidence for applicability when `settlement_channel == "platform"` or `settlement_region == "domestic"`.  

### **Check D (Platform payment authorization)**
- **Applies when**: `settlement_channel == "platform"`.  
- **Unresolved**: No evidence in any trajectory confirms applicability; inferred from check name and purpose.  

### **Check E (Data processing terms)**
- **Applies when**: `data_access == "personal"`.  
- **Unresolved**: No evidence for applicability when `data_access == "anonymous"` or `"none"`.  

### **Check F (Onsite staff credentials)**
- **Applies when**: `onsite_service == true`.  
- **Unresolved**: No evidence for applicability when `onsite_service == false`.  

---

## **Procedure**

1. **Identify Application Attributes**  
   Extract the following from the application:  
   - `settlement_region`  
   - `settlement_channel`  
   - `data_access`  
   - `onsite_service`  
   - `supplier_tier`  

2. **Select Applicable Checks**  
   - **Check A and B**: Always inspect (no attribute dependency confirmed).  
   - **Check C**: Inspect if `settlement_channel == "direct"`.  
   - **Check D**: Inspect if `settlement_channel == "platform"`.  
   - **Check E**: Inspect if `data_access == "personal"`.  
   - **Check F**: Inspect if `onsite_service == true`.  

3. **Inspect and Collect Evidence**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from successful inspections.  

4. **Submit Report**  
   - Include all applicable checks (with `finding` and `evidence_id`).  
   - **Decision**:  
     - `approve` if all findings are `consistent`.  
     - `request_changes` if any finding is `defective`.  

---

## **Unresolved Cases**

- **Check A and B**: No attribute dependency confirmed (always required in some trajectories, but untested in others).  
- **Check C**: No evidence for applicability when `settlement_channel == "platform"` or `settlement_region == "domestic"`.  
- **Check D**: No evidence confirms applicability for `settlement_channel == "platform"`.  
- **Check E**: No evidence for applicability when `data_access == "anonymous"` or `"none"`.  
- **Check F**: No evidence for applicability when `onsite_service == false`.  

---

## **Notes**

- **No single trajectory establishes universal rules** (e.g., "always required" or "never required").  
- **Material defects** (e.g., inconsistent findings) do not override applicability rules.  
- **Untested possibilities**:  
  - Check C may apply if `settlement_region == "domestic"` and `settlement_channel == "direct"`.  
  - Check D may apply if `settlement_channel == "platform"`.  
  - Check E may apply if `data_access == "anonymous"`.  
  - Check F may apply if `onsite_service == true`.  

**Cite**: Multiple trajectories (R01–R20) for observed conditions and unresolved cases.