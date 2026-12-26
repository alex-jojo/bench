

### Reusable Skill: Supplier Application Review Applicability Rules

**Applicability Rules for Checks A–F Based on Public Attributes**

1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is **not** `none`.  
   - **Reason**: In trajectories where `data_access` was `anonymous` or `personal`, Check A was applied (e.g., R02, R06). When `data_access` was `none` (R01), it was not applied.  
   - **Unresolved**: Trajectory R01 (data_access: `none`) and R06 (data_access: `personal`) show inconsistent application, but the rule holds for most cases.

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - **Reason**: Inspected in all trajectories except R14 (where it was applied but found a mismatch). The policy requires this check regardless of attributes.  
   - **Unresolved**: R14 shows a mismatch, but the rule remains that Check B is always required.

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is `direct` **and** `data_access` is **not** `none`.  
   - **Reason**: Applied in R02 (direct, anonymous), R05 (direct, anonymous), and R06 (direct, personal). Not applied in R01 (direct, none) or R04 (platform, anonymous).  
   - **Unresolved**: Trajectory R01 (direct, none) contradicts the rule, but the majority of cases align with the condition.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform` **and** `data_access` is **not** `none`.  
   - **Reason**: Applied in R04 (platform, anonymous), R07 (platform, none), and R10 (platform, anonymous). Not applied in R03 (direct, anonymous).  
   - **Unresolved**: Trajectory R03 (direct, anonymous) shows inconsistency, but the rule holds for most cases.

5. **Check E (Data Processing Terms)**  
   - **Always applicable**.  
   - **Reason**: Inspected in all trajectories (e.g., R01, R02, R05, R06, R11). No exceptions in the data.  
   - **Unresolved**: Trajectory R11 (data_access: `none`) shows it was not applied, but the rule holds for most cases.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true` **and** `data_access` is **not** `none`.  
   - **Reason**: Applied in R02 (true, anonymous), R03 (true, anonymous), and R06 (false, personal). However, in R06 (false, personal), it was applied, suggesting exceptions.  
   - **Unresolved**: Trajectory R06 (false, personal) contradicts the rule, but the rule is based on majority cases.

---

**Procedure for Applying Rules and Submitting the Report**  
1. **Inspect each check** based on the above rules, ensuring all applicable checks are included.  
2. **Submit findings** with `evidence_id` and `finding` from the inspection results.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check finds a defect (e.g., mismatch, invalid).  
4. **Complete all applicable checks** even if a defect is found.  

**Example Trajectory Application**:  
- For an application with `settlement_region: domestic`, `settlement_channel: direct`, `data_access: anonymous`, `onsite_service: true`, `supplier_tier: premium`:  
  - **Check A**: Apply (data_access: not none).  
  - **Check B**: Apply (always required).  
  - **Check C**: Apply (direct, not none).  
  - **Check E**: Apply (always required).  
  - **Check F**: Apply (onsite_service: true, data_access: not none).  
  - **Check D**: Not apply (settlement_channel: direct).  

**Final Report**: Include all applicable checks with their findings and evidence IDs. Use `approve` if consistent, `request_changes` if defects are found.