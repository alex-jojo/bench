---
name: multi-select-pr05-r05
description: |
  Skill Output
---

### Skill Output

**Supported Rules and Applicability**  
Based on the observed trajectory (R05, step 5), the following rules govern check applicability for the supplier application:

1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) regardless of attributes.  
   - **Condition**: No dependency on public attributes (e.g., `settlement_region`, `data_access`, etc.).  

2. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) regardless of attributes.  
   - **Condition**: No dependency on public attributes.  

3. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: The check was applied (reward 1) because `settlement_channel` is "platform".  
   - **Condition**: If `settlement_channel` = "platform", then check D is required.  

4. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is **true**.  
   - **Evidence**: The check was applied (reward 1) because `onsite_service` is "true".  
   - **Condition**: If `onsite_service` = "true", then check F is required.  

5. **Check C (Direct settlement documents)**  
   - **Applicability**: **Unresolved**.  
   - **Evidence**: Not inspected in this trajectory.  
   - **Condition**: No evidence in this case to determine applicability.  

6. **Check E (Data processing terms)**  
   - **Applicability**: **Unresolved**.  
   - **Evidence**: Not inspected in this trajectory.  
   - **Condition**: No evidence in this case to determine applicability.  

---

**Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, determine applicability based on the five public attributes:  
   - **Check A/B**: Always required.  
   - **Check D**: If `settlement_channel` = "platform".  
   - **Check F**: If `onsite_service` = "true".  
   - **Checks C/E**: Require further evidence (not observed here).  
3. Submit a report containing **only applicable checks**, their findings, and evidence IDs.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent (e.g., "consistent" findings).  
   - **Request changes** if any check has a defective finding (e.g., "defective" evidence).  

---

**Unresolved Cases**  
- **Check C**: Not inspected in this trajectory. Its applicability depends on `settlement_region` (e.g., "overseas") or other attributes not observed here.  
- **Check E**: Not inspected. Its applicability depends on `data_access` (e.g., "personal") or other attributes not observed here.  

---

**Report Submission Example**  
For the given application (P1, attributes: `settlement_channel="platform"`, `onsite_service=true`):  
- **Applicable checks**: A, B, D, F.  
- **Findings**: All consistent (e.g., "consistent" for each).  
- **Decision**: `approve` (as in R05).  

**Tool Calls**:  
- Use `inspect(application_id, check_id)` for A, B, D, F.  
- Submit report with `submit_report(application_id, report)` after all applicable checks are inspected.  

**Note**: This skill assumes the organization’s fixed policy and ignores material defects during applicability determination. Final decisions depend on observed findings, not untested possibilities.
