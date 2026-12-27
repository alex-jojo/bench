

### Reusable Skill: Supplier Application Review Check Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always applied.  
- **Condition**: Not dependent on public attributes (e.g., supplier_tier, settlement_region, etc.).  
- **Observations**: Applied in R02, R05, R06, R08, R12, R13, R18.  
- **Finding**: Consistent or mismatch based on applicant/credential name comparison.  

#### **Check B: Account Ownership**  
- **Applicability**: Always applied.  
- **Condition**: Not dependent on public attributes (e.g., supplier_tier, data_access, etc.).  
- **Observations**: Applied in R01, R02, R03, R05, R06, R08, R12, R13, R15, R16, R17, R18, R20.  
- **Finding**: Consistent or mismatch based on account owner entity ID comparison.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Applied when **settlement_channel is "direct"**.  
- **Condition**: Based on `settlement_channel` and `data_access` (e.g., personal data).  
- **Observations**: Applied in R03, R07, R12, R13, R19.  
- **Finding**: Consistent or missing based on document validity.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Applied when **settlement_channel is "platform"**.  
- **Condition**: Based on `settlement_channel` and `data_access` (e.g., anonymous data).  
- **Observations**: Applied in R04, R06, R07, R13, R16, R18.  
- **Finding**: Consistent or mismatch based on platform authorization.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Always applied.  
- **Condition**: Not dependent on public attributes (e.g., supplier_tier, onsite_service, etc.).  
- **Observations**: Applied in R01, R03, R04, R07, R14, R16, R19.  
- **Finding**: Consistent or missing based on terms (e.g., purpose limitation, access controls).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Always applied.  
- **Condition**: Not dependent on public attributes (e.g., supplier_tier, data_access, etc.).  
- **Observations**: Applied in R01, R03, R04, R05, R06, R07, R12, R13, R15, R17, R18, R20.  
- **Finding**: Consistent or invalid based on onsite staff qualifications.  

---

### **Procedure for Submitting the Report**  
1. **Inspect all applicable checks** based on the above rules.  
2. **Include only checks that apply** (e.g., Check B, E, F always apply; C and D based on `settlement_channel`).  
3. **Use findings and evidence IDs** from the first valid inspection of each check.  
4. **Decision**:  
   - **Approve** if all checks pass (e.g., consistent findings).  
   - **Request changes** if any check fails (e.g., mismatch, invalid, missing).  
5. **Submit the report** with the `submit_report` tool, including all applicable checks and the final decision.  

### **Unresolved Cases**  
- **Check A**: No clear attribute-based rule; applied in some cases but not always.  
- **Check C/D**: Applied based on `settlement_channel`, but exceptions exist (e.g., R01 for C).  
- **Check F**: Always applied, but findings vary (e.g., invalid qualifications).  

This skill ensures all checks are applied according to the fixed policy, leveraging public attributes where possible and handling exceptions based on observed evidence.