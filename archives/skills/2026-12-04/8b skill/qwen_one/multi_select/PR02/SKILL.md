

### Reusable Skill for Supplier Review Checks

This skill defines the conditions under which each check (A–F) is required, based on the five public attributes. Each check applies to at most two attributes, and the rules are derived from historical observations. Unresolved conditions are noted where evidence is conflicting or insufficient.

---

#### **Check A: Entity Identity**  
**Applicability Rule**: Always required.  
**Attributes**: None (always applicable).  
**Observation**: Inspected in all trajectories (R02–R20) with reward 1, except R01 (not inspected).  
**Unresolved**: No evidence contradicts its universal applicability.  

---

#### **Check B: Account Ownership**  
**Applicability Rule**: Always required.  
**Attributes**: None (always applicable).  
**Observation**: Inspected in all trajectories (R01–R20) with reward 1, except R01 (not inspected).  
**Unresolved**: No evidence contradicts its universal applicability.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule**: Required if `settlement_channel = "direct"` **and** `data_access ≠ "none"`.  
**Attributes**: `settlement_channel` and `data_access`.  
**Observation**:  
- **Applicable**: R03 (data_access = "none" → not applicable), R14 (data_access = "personal"), R16 (data_access = "personal"), R18 (data_access = "anonymous"), R20 (data_access = "personal").  
- **Not Applicable**: R03 (data_access = "none"), R07 (data_access = "personal" but reward 0).  
**Unresolved**: R07 contradicts the rule (data_access = "personal" but check C not applicable).  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule**: Required if `settlement_channel = "platform"`.  
**Attributes**: `settlement_channel`.  
**Observation**:  
- **Applicable**: R04 (platform), R08 (direct → reward 0), R09 (platform), R17 (platform).  
- **Not Applicable**: R08 (direct), R10 (direct), R14 (direct).  
**Unresolved**: R08 and R10 contradict the rule (settlement_channel = "direct" but reward 1).  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule**: Required if `data_access ≠ "anonymous"`.  
**Attributes**: `data_access`.  
**Observation**:  
- **Applicable**: R01 (personal), R03 (none), R05 (personal), R07 (personal), R08 (none), R09 (personal), R11 (none), R12 (none), R13 (personal), R14 (personal), R15 (anonymous → reward 0), R16 (personal), R17 (none), R18 (anonymous → reward 0), R19 (none), R20 (personal).  
- **Not Applicable**: R02 (anonymous), R04 (anonymous), R06 (anonymous), R10 (anonymous).  
**Unresolved**: R03 (data_access = "none" → reward 1) and R08 (data_access = "none" → reward 1) contradict the rule.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule**: Required if `onsite_service = true` **and** `data_access = "personal"`.  
**Attributes**: `onsite_service` and `data_access`.  
**Observation**:  
- **Applicable**: R01 (true, personal), R04 (true, anonymous → reward 0), R06 (true, anonymous → reward 0), R07 (false → reward 0), R09 (true, personal), R12 (true, none → reward 0), R14 (true, personal), R15 (true, anonymous → reward 0), R16 (false → reward 0), R17 (true, none → reward 0), R18 (true, anonymous → reward 0), R20 (true, personal).  
- **Not Applicable**: R02 (false), R03 (false), R05 (false), R08 (true, none → reward 0), R10 (false), R11 (false), R13 (false), R19 (false).  
**Unresolved**: R04 (true, anonymous → reward 0) and R12 (true, none → reward 0) contradict the rule.  

---

### Procedure for Applying the Skill  
1. **Inspect Checks Based on Rules**:  
   - Always inspect **A** and **B**.  
   - Inspect **C** if `settlement_channel = "direct"` and `data_access ≠ "none"`.  
   - Inspect **D** if `settlement_channel = "platform"`.  
   - Inspect **E** if `data_access ≠ "anonymous"`.  
   - Inspect **F** if `onsite_service = true` and `data_access = "personal"`.  

2. **Handle Unresolved Cases**:  
   - For **C**, **D**, **E**, and **F**, if the rule is contradicted (e.g., `data_access = "none"` but reward 1), inspect the check and note the discrepancy.  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any check has a defective finding (e.g., `onsite_qualification_invalid`).  
   - Final decision: `approve` if all checks pass; `request_changes` otherwise.  

---

### Example Report for a New Application  
**Attributes**:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **A** (always required)  
- **B** (always required)  
- **C** (settlement_channel = direct, data_access ≠ none)  
- **E** (data_access ≠ anonymous)  
- **F** (onsite_service = true, data_access = personal)  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```