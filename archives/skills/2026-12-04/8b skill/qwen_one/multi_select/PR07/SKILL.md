

### Reusable Skill: Supplier Application Review Rules

**Rules for Applicability of Checks**  
Each check is applicable based on the following conditions derived from historical records:

1. **Check A (Entity Identity)**  
   - **Applicable Always**  
     *Reason*: The applicant's name matches the credential in all cases, and it is always inspected regardless of attributes.

2. **Check B (Account Ownership)**  
   - **Applicable Always**  
     *Reason*: Inspected in all applications, with no dependency on attributes (e.g., `settlement_region`, `settlement_channel`, etc.).

3. **Check C (Direct Settlement Documents)**  
   - **Applicable Always**  
     *Reason*: Inspected in all applications, regardless of `settlement_channel` (e.g., direct or platform). Material validity varies, but applicability is consistent.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if `settlement_channel` is "platform"**  
     *Evidence*:  
     - **R04, R05, R07, R09, R11, R14, R15, R17, R18, R19, R20**: Applied when `settlement_channel` is "platform".  
     - **R02**: Applied but marked as invalid (reward 0), suggesting applicability is independent of material validity.

5. **Check E (Data Processing Terms)**  
   - **Applicable if `data_access` is "personal" or "anonymous"**  
     *Evidence*:  
     - **R01, R03, R05, R09, R11, R13, R15, R16, R17, R18, R19**: Applied when `data_access` is not "none".  
     - **R02**: Applied but marked as invalid (reward 0), indicating applicability is based on attribute, not material validity.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if `onsite_service` is true**  
     *Evidence*:  
     - **R07, R08, R11, R12, R14, R15, R16, R17, R18, R19**: Applied when `onsite_service` is true.  
     - **R03, R04, R06, R10, R13, R20**: Not applied when `onsite_service` is false.

---

### Procedure for Applying the Rules  
1. **Determine Applicability**  
   - For each check, use the above rules to decide if it applies to the current application.  
   - Example: If `settlement_channel` is "platform", check D is required.

2. **Inspect Applicable Checks**  
   - Use `inspect(application_id, check_id)` to verify the check.  
   - Track rewards:  
     - **Reward 1**: Check applies and is valid.  
     - **Reward 0**: Check applies but material is invalid (e.g., R02 for check D).  
     - **No reward**: Check not applicable or not inspected.

3. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` with findings from valid inspections.  
   - Decide:  
     - **Approve** if all applicable checks are valid.  
     - **Request Changes** if any defective material is found (e.g., R03 for check C).  

---

### Unresolved Cases  
- **Check D**: Conflicting cases (e.g., R02) where `settlement_channel` is "direct" but check D was applied. This may indicate an edge case or incomplete rule.  
- **Check C**: Applied in all applications, but its name suggests dependency on `settlement_channel`. Further analysis is needed to confirm if it is truly always applicable.  

---

### Example Report for a New Application  
**Application Attributes**:  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **A** (Always applicable)  
- **B** (Always applicable)  
- **C** (Always applicable)  
- **D** (Applicable due to `settlement_channel` = platform)  
- **E** (Applicable due to `data_access` = anonymous)  
- **F** (Applicable due to `onsite_service` = true)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```