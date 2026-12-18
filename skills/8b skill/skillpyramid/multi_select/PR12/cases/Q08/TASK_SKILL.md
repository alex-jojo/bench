# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application using attribute-driven check applicability and submit a findings report based on policy rules.

## Possible Strategies
1. Identify applicable checks using attribute combinations (data_access, settlement_channel, settlement_region, supplier_tier, onsite_service)
2. Inspect required materials for each check
3. Document findings and evidence IDs
4. Submit comprehensive review report with decision

## Retrieved Lessons
- **Check E (Data processing terms)**: Required when `data_access = "personal"` and `supplier_tier = "premium"` (confirmed in R07, R10, R18)
- **Check A (Entity identity)**: Required for `supplier_tier = "premium"` (confirmed in R07, R10, R17)
- **Check B (Account ownership)**: Required for `supplier_tier = "premium"` (confirmed in R07, R10, R17)
- **Check D (Platform payment authorization)**: Inapplicable when `settlement_region = "overseas"` (confirmed in R18), even with `settlement_channel = "platform"`

## Execution Checklist
1. **Inspect Check E** (data_access = "personal", supplier_tier = "premium")  
   - Verify purpose limitation, access control, and deletion terms are present  
   - Use `inspect(P1, E)`  

2. **Inspect Check A** (supplier_tier = "premium")  
   - Compare applicant's name with credential  
   - Use `inspect(P1, A)`  

3. **Inspect Check B** (supplier_tier = "premium")  
   - Compare applicant's entity ID with account owner's  
   - Use `inspect(P1, B)`  

4. **Submit Report**  
   - Include findings and evidence IDs from applicable checks  
   - Use `submit_report(P1, {checks: [...], decision: "approve" or "request_changes"})`  

## Cautions
- **Check D** is inapplicable due to `settlement_region = "overseas"` despite `settlement_channel = "platform"`  
- **Check F** is not required as `onsite_service = false`  
- **Check C** is not required as `settlement_region = "overseas"`  
- Always verify findings for defects before finalizing decision  

Current observations and environment feedback always override this skill.