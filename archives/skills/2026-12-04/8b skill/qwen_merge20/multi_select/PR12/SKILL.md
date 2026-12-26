

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect mandatory checks**: Always inspect **Check A** (Entity identity) and **Check B** (Account ownership).  
2. **Conditional checks**:  
   - Inspect **Check C** (Direct settlement documents) if `settlement_channel == "direct"`.  
   - Inspect **Check D** (Platform payment authorization) if `settlement_channel == "platform"`.  
   - Inspect **Check E** (Data processing terms) if `data_access != "none"` (i.e., "anonymous" or "personal").  
   - Inspect **Check F** (Onsite staff credentials) if `onsite_service == true`.  
3. **Submit report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  
   - Reserve one call for `submit_report`.  

---

## Conditional Rules

### Check A (Entity identity)  
- **Always applicable** (reward 1 in R01, R02, R05, R08, R10, R13, R15, R17, R18, R20).  
- **Unresolved**: May depend on `supplier_tier` (R07, R11, R16).  

### Check B (Account ownership)  
- **Always applicable** (reward 1 in R01, R02, R05, R08, R10, R13, R15, R17, R18, R20).  
- **Conditional**: Required if `supplier_tier == "premium"` (R04, R09, R11, R16).  
- **Unresolved**: Policy allows dependency on `supplier_tier` or `settlement_region`.  

### Check C (Direct settlement documents)  
- **Applicable if** `settlement_channel == "direct"` (R02, R03, R04, R06, R09, R12, R13, R19, R20).  
- **Inapplicable if** `settlement_channel == "platform"` (R01, R02, R04, R06, R09, R12, R13, R19, R20).  
- **Unresolved**: May depend on `settlement_region` (R14).  

### Check D (Platform payment authorization)  
- **Applicable if** `settlement_channel == "platform"` (R02, R03, R04, R06, R09, R12, R13, R19, R20).  
- **Inapplicable if** `settlement_channel == "direct"` (R01, R02, R04, R06, R09, R12, R13, R19, R20).  
- **Unresolved**: May depend on `settlement_region` (R14).  

### Check E (Data processing terms)  
- **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal") (R01, R02, R03, R04, R05, R06, R07, R08, R10, R11, R12, R13, R15, R17, R19, R20).  
- **Inapplicable if** `data_access == "none"` (R19).  
- **Unresolved**: May depend on `supplier_tier` (R07, R11).  

### Check F (Onsite staff credentials)  
- **Applicable if** `onsite_service == true` (R02, R03, R04, R06, R07, R09, R10, R11, R12, R13, R15, R17, R19, R20).  
- **Inapplicable if** `onsite_service == false` (R01, R02, R04, R06, R09, R12, R13, R19, R20).  
- **Unresolved**: May depend on `supplier_tier` (R04, R11).  

---

## Unresolved Cases

1. **Check A**: May depend on `supplier_tier` or `settlement_region`.  
2. **Check B**: May depend on `supplier_tier` or `settlement_region`.  
3. **Check C**: May depend on `settlement_region`.  
4. **Check D**: May depend on `settlement_region`.  
5. **Check E**: May depend on `supplier_tier`.  
6. **Check F**: May depend on `supplier_tier`.  

---

## Notes

- **Conflicts**:  
  - Check B appears to be always required (R01–R20), but some sources suggest dependency on `supplier_tier` (R04, R09, R11, R16). This remains unresolved.  
  - Check C and D are mutually exclusive based on `settlement_channel`.  
  - Check E is mutually exclusive with `data_access == "none"`.  

- **Generalization**: Rules are derived from observed conditions in trajectories (R01–R20). Additional data may refine or contradict these rules.  

- **Material Validity**: A defective finding (e.g., `subject_identity_mismatch`) does not invalidate applicability.  

- **Budget**: Use 12 tool calls (including submission).  
``` 

This skill synthesizes the rules from all 20 sources, prioritizes consistent conditions, and explicitly notes unresolved cases where dependencies on untested attributes (e.g., `supplier_tier`, `settlement_region`) may exist.