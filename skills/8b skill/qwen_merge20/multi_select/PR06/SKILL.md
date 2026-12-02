

```markdown
# Supplier Application Review Skill (PR06)

## **Applicability Rules**

### **Check A (Entity Identity)**  
- **Applicable Always** (no attribute dependency confirmed).  
- **Evidence**: Reward 1 in multiple trajectories (R01, R02, R05, R07, R10, R13, R15, R19).  
- **Unresolved**: May depend on `supplier_tier` or other attributes not tested.  

### **Check B (Account Ownership)**  
- **Applicable if** `applicant_entity_id == account_owner_entity_id`.  
- **Evidence**: Reward 1 in R01, R02, R05, R07, R10, R13, R15, R19.  
- **Unresolved**: May depend on `supplier_tier` or other attributes not tested.  

### **Check C (Direct Settlement Documents)**  
- **Applicable if** `settlement_channel == "direct"`.  
- **Evidence**: Reward 1 in R01, R02, R03, R04, R06, R09, R10, R13, R17, R18, R20.  
- **Ruled Out**: Not applicable if `settlement_channel == "platform"` (R02, R03, R04, R18).  

### **Check D (Platform Payment Authorization)**  
- **Applicable if** `settlement_channel == "platform"`.  
- **Evidence**: Reward 1 in R02, R03, R04, R06, R10, R13, R15, R17, R18, R20.  
- **Ruled Out**: Not applicable if `settlement_channel == "direct"` (R02, R03, R04, R18).  

### **Check E (Data Processing Terms)**  
- **Applicable if** `data_access == "personal"`.  
- **Evidence**: Reward 1 in R03, R06, R09, R10, R13, R15, R17, R19.  
- **Unresolved**: May depend on `supplier_tier` or other attributes not tested.  

### **Check F (Onsite Staff Credentials)**  
- **Applicable if** `onsite_service == true`.  
- **Evidence**: Reward 1 in R01, R02, R03, R04, R06, R09, R10, R13, R15, R17, R18, R20.  
- **Ruled Out**: Not applicable if `onsite_service == false` (R02, R03, R04, R18).  

---

## **Procedure for Applying Rules**

1. **Determine Applicability**:  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check D** if `settlement_channel == "platform"`.  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Always inspect **Check A** and **Check B** (no attribute dependency confirmed).  

2. **Inspect Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  
   - Continue inspecting all applicable checks even if a defective finding is found.  

3. **Submit Report**:  
   - Use `submit_report(application_id, report)` with all applicable checks, findings, and evidence IDs.  
   - **Decision**:  
     - `approve` if all applicable checks have consistent findings.  
     - `request_changes` if any applicable check has a defective finding.  

---

## **Unresolved Cases**

- **Check A and B**:  
  - No confirmed attribute dependency. May always apply or depend on untested factors (e.g., `supplier_tier`).  

- **Check E**:  
  - Applicability may depend on `supplier_tier` or other attributes not tested.  

- **Check C, D, E, F**:  
  - Rules are confirmed for specific attributes but untested for interactions (e.g., `settlement_region`, `data_access` combinations).  

---

## **Notes**

- **Defective Material**: A defective finding (e.g., mismatch in Check B) does not invalidate applicability rules.  
- **Budget Constraints**: Use up to 12 tool calls, prioritizing checks with clear rules (C, D, F) first.  
- **Fixed Policy**: Each check is a Boolean function of at most two attributes, independent of IDs or material quality.  

---

## **Citations**

- **Check C**: R01, R02, R03, R04, R06, R09, R10, R13, R17, R18, R20.  
- **Check D**: R02, R03, R04, R06, R10, R13, R15, R17, R18, R20.  
- **Check E**: R03, R06, R09, R10, R13, R15, R17, R19.  
- **Check F**: R01, R02, R03, R04, R06, R09, R10, R13, R15, R17, R18, R20.  
- **Check A and B**: R01, R02, R05, R07, R10, R13, R15, R19.  

This skill is provisional and requires validation with additional trajectories to confirm unresolved cases.
```