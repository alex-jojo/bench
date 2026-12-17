

```markdown
# Supplier Application Review Skill

## **Application Procedure**
1. **Always Inspect**:  
   - **Check A (Entity Identity)**: Required for all applications.  
   - **Check B (Account Ownership)**: Required if `supplier_tier == "premium"`.  
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.  
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.  
   - **Check E (Data Processing Terms)**: Required if `data_access != "none"` (i.e., `anonymous` or `personal`).  
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  
   - Complete all checks even if a defect is found.  

---

## **Conditional Rules**
- **Check A**: Always required.  
- **Check B**: Required if `supplier_tier == "premium"`.  
- **Check C**: Required if `settlement_channel == "direct"`.  
- **Check D**: Required if `settlement_channel == "platform"`.  
- **Check E**: Required if `data_access != "none"`.  
- **Check F**: Required if `onsite_service == true`.  

---

## **Unresolved Cases**
1. **Check B**:  
   - Uncertainty exists about applicability for `supplier_tier == "standard"`.  
   - May depend on hidden entity ID comparisons not tied to public attributes.  

2. **Check C**:  
   - Confirmed for `settlement_channel == "direct"`; no data for `settlement_channel == "platform"`.  
   - May depend on `settlement_region` (e.g., `overseas`), but untested.  

3. **Check D**:  
   - Confirmed for `settlement_channel == "platform"`; no data for `settlement_channel == "direct"`.  
   - May depend on `settlement_region` (e.g., `overseas`), but untested.  

4. **Check E**:  
   - Confirmed for `data_access != "none"`; no data for `data_access == "none"`.  
   - May interact with `supplier_tier` (e.g., `premium`), but untested.  

5. **Check F**:  
   - Confirmed for `onsite_service == true`; no data for `onsite_service == false`.  
   - May depend on `data_access` (e.g., `personal`), but untested.  

---

## **Decision Logic**
- **Approve** if all applicable checks are consistent.  
- **Request Changes** if any applicable check has a defective finding (e.g., mismatch, missing terms).  

---

## **Citations**
- **Check A**: Trajectory R01, R03, R06, R08, R11, R12, R17, R18, R19, R20.  
- **Check B**: Trajectory R01, R02, R04, R05, R10, R11, R12, R17, R19, R20.  
- **Check C**: Trajectory R02, R04, R08, R11, R15, R17, R18.  
- **Check D**: Trajectory R02, R04, R09, R17, R18.  
- **Check E**: Trajectory R02, R04, R06, R07, R08, R10, R11, R12, R15, R17, R18, R20.  
- **Check F**: Trajectory R02, R04, R06, R08, R10, R11, R12, R15, R17, R18, R19, R20.  

**Note**: This skill is provisional. Further data is required to resolve unresolved cases.  
```