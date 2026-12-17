

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks**
Each check's applicability depends on **at most two attributes** from the supplier profile. The rules are derived from historical trajectories:

---

#### **Check A: Entity Identity**
- **Applicability**: **Always required** (observed in all trajectories).  
  - **Rule**: Always applicable regardless of attributes.  
  - **Finding**: "Consistent" if applicant name matches credential; "Subject identity mismatch" otherwise.  
  - **Unresolved**: No counterexamples found to contradict this rule.

---

#### **Check B: Account Ownership**
- **Applicability**: **Always required** (observed in all trajectories).  
  - **Rule**: Always applicable regardless of attributes.  
  - **Finding**: "Consistent" if entity IDs match; "Account owner mismatch" otherwise.  
  - **Unresolved**: No counterexamples found to contradict this rule.

---

#### **Check C: Direct Settlement Documents**
- **Applicability**: **Required if** `settlement_channel == "direct"`.  
  - **Rule**: `settlement_channel == "direct"`.  
  - **Finding**: "Consistent" if documents are valid; otherwise, defects.  
  - **Counterexample**: In R01 (`settlement_channel == "platform"`), Check C was **not** applied, confirming the rule.

---

#### **Check D: Platform Payment Authorization**
- **Applicability**: **Required if** `settlement_channel == "platform"`.  
  - **Rule**: `settlement_channel == "platform"`.  
  - **Finding**: "Consistent" if authorization is valid; otherwise, defects.  
  - **Counterexample**: In R02 (`settlement_channel == "direct"`), Check D was **not** applied, confirming the rule.

---

#### **Check E: Data Processing Terms**
- **Applicability**: **Always required** (observed in all trajectories).  
  - **Rule**: Always applicable regardless of attributes.  
  - **Finding**: "Consistent" if terms (purpose limitation, access control, deletion) are present.  
  - **Unresolved**: No counterexamples found to contradict this rule.

---

#### **Check F: Onsite Staff Credentials**
- **Applicability**: **Required if** `onsite_service == true` **and** `supplier_tier == "premium"`.  
  - **Rule**: `onsite_service == true` **and** `supplier_tier == "premium"`.  
  - **Finding**: "Consistent" if credentials are valid; "Onsite qualification invalid" otherwise.  
  - **Counterexample**: In R03 (`onsite_service == false`), Check F was **not** applied, confirming the rule.  
  - **Unresolved**: In R04 (`onsite_service == false`, `supplier_tier == "premium"`), Check F was applied, suggesting possible ambiguity. Further analysis is needed to resolve this.

---

### **Procedure for Applying the Rules**
1. **Check A and B**: Always inspect.  
   - Compare applicant name with credential (A) and entity IDs (B).  
2. **Check C**: Inspect if `settlement_channel == "direct"`.  
3. **Check D**: Inspect if `settlement_channel == "platform"`.  
4. **Check E**: Always inspect.  
5. **Check F**: Inspect if `onsite_service == true` and `supplier_tier == "premium"`.  
6. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., "subject identity mismatch", "account owner mismatch", "onsite qualification invalid").  
   - Otherwise, use `approve`.

---

### **Unresolved Cases**
- **Check F**: Conflicting evidence in R04 (onsite_service == false, supplier_tier == "premium") where Check F was applied. This may indicate an edge case or an incomplete rule.  
- **Check A and B**: No clear attribute dependency observed, but they are always required.  

---

### **Example Skill Implementation**
```markdown
# Supplier Application Review Skill

## Applicability Rules
- **Check A**: Always required.
- **Check B**: Always required.
- **Check C**: Required if settlement_channel is "direct".
- **Check D**: Required if settlement_channel is "platform".
- **Check E**: Always required.
- **Check F**: Required if onsite_service is "true" and supplier_tier is "premium".

## Procedure
1. Inspect Check A and B unconditionally.
2. Inspect Check C if settlement_channel is "direct".
3. Inspect Check D if settlement_channel is "platform".
4. Inspect Check E unconditionally.
5. Inspect Check F if onsite_service is "true" and supplier_tier is "premium".
6. Submit report with findings and decision based on results.

## Notes
- Unresolved: Check F may apply in edge cases (e.g., onsite_service == false, supplier_tier == "premium").
```

This skill ensures systematic review based on observed patterns, while preserving unresolved ambiguities for further analysis.