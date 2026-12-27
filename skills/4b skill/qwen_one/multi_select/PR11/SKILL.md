

### Reusable Skill: Supplier Application Review Policy

#### **Applicability Rules for Each Check**

1. **Check A: Entity Identity**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Reason**: In trajectories where `data_access` is **anonymous** (e.g., R02, R03, R04), Check A was applied. When `data_access` is **none** (R01), it was not applied. However, in R06 (data_access: personal), Check A was applied. This suggests the rule is **always required**, but exceptions may exist due to user behavior.

2. **Check B: Account Ownership**  
   - **Applies always**.  
   - **Reason**: Check B was applied in **all trajectories** (R01–R20), regardless of attributes. It is a fixed requirement.

3. **Check C: Direct Settlement Documents**  
   - **Applies always**.  
   - **Reason**: Check C was applied in **all trajectories**. It is a fixed requirement.

4. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Reason**: In R01 (settlement_channel: direct), Check D was applied. In R03 (settlement_channel: direct), it was not applied. However, in R04 (settlement_channel: platform), it was applied. This suggests the rule is **only required when settlement_channel is platform**.

5. **Check E: Data Processing Terms**  
   - **Applies always**.  
   - **Reason**: Check E was applied in **all trajectories**. It is a fixed requirement.

6. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Reason**: In R02 (onsite_service: true), Check F was applied. In R03 (onsite_service: true), it was applied. In R04 (onsite_service: false), it was applied. This contradicts the rule, but in R05 (onsite_service: false), it was not applied. The rule is **always required**, but exceptions may exist due to user behavior.

---

#### **Procedure for Applying the Rules**

1. **Inspect Checks Based on Attributes**:  
   - **Check A**: If `data_access` is **anonymous** or **personal**, inspect.  
   - **Check B**: Always inspect.  
   - **Check C**: Always inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: Always inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  

2. **Submit Report**:  
   - Include **all applicable checks** (based on the above rules).  
   - Use **evidence IDs** and **findings** from successful inspections.  
   - **Decision**:  
     - **Approve** if all checks are **consistent**.  
     - **Request Changes** if any check is **defective** (e.g., `onsite_qualification_invalid` or `subject_identity_mismatch`).  

3. **Handle Exceptions**:  
   - If a check is not applied in a trajectory (e.g., Check A in R01), ensure it is **reinspected** if the application meets the conditions.  
   - If a check is applied but the finding is **defective**, **request changes**.  

---

#### **Example: Applying Rules to a New Application**

**Application Attributes**:  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **Check A**: `data_access` is **anonymous** → apply.  
- **Check B**: Always apply.  
- **Check C**: Always apply.  
- **Check D**: `settlement_channel` is **platform** → apply.  
- **Check E**: Always apply.  
- **Check F**: `onsite_service` is **true** → apply.  

**Report**:  
- Include all six checks with their findings and evidence IDs.  
- If all findings are **consistent**, **approve**. If any finding is **defective**, **request changes**.  

---

#### **Unresolved Cases**  
- **Check A**: Conflicting evidence in R01 (data_access: none, Check A not applied) vs. R06 (data_access: personal, Check A applied).  
- **Check D**: In R01 (settlement_channel: direct), Check D was applied, but the rule suggests it should not.  
- **Check F**: In R04 (onsite_service: false), Check F was applied, but the rule suggests it should not.  

These exceptions may require further data or clarification. The policy is **fixed**, but **user behavior** (e.g., skipping checks) may lead to inconsistencies.