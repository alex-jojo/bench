---
name: multi-select-pr10-r11
description: |
  Supplier Application Review Rules with Direct Settlement Document Verification
---

### Supplier Application Review Rules with Direct Settlement Document Verification

**Supported Rules:**
1. **Check A (Entity identity)** applies **if** `supplier_tier` is `premium`.  
   - *Evidence*: `supplier_tier: premium` → Check A is required.  

2. **Check B (Account ownership)** applies **if** `data_access` is `anonymous`.  
   - *Evidence*: `data_access: anonymous` → Check B is required.  

3. **Check F (Onsite staff credentials)** applies **if** `onsite_service` is `true`.  
   - *Evidence*: `onsite_service: true` → Check F is required.  

**Procedure:**  
1. Inspect **A, B, F** if their conditions match (premium tier, anonymous data access, onsite service).  
2. If `settlement_channel == "direct"`, invoke the shared [check-direct-settlement-documents] skill.  
3. Submit a report with findings and evidence IDs.  
4. Use `request_changes` if any applicable check has a defective finding.  
5. Complete remaining checks even after defects.  

**Citations:**  
- Policy: Each check depends on at most two attributes, independent of other checks.  

**Limitations:**  
- Rules for D, E remain unresolved without additional data.  
- A single example cannot establish universal rules (e.g., "always" or "never").  

**Decision Logic:**  
- If any applicable check has a defective finding, use `request_changes`.  
- Otherwise, approve the application.

[reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]
