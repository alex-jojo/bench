# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy, determining which checks (A–F) apply based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check to relevant attributes based on the fixed review policy.  
2. Determine applicability by evaluating the current application's attribute values.  
3. Inspect applicable checks using the `inspect` tool.  
4. Submit a report with findings and decision (`approve` or `request_changes`).  

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes.  
- **Check B (Account Ownership)**: Applicable when `settlement_region` is domestic (current value: domestic).  
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel` is platform (current value: platform).  
- **Check E (Data Processing Terms)**: Applicable when `data_access` is personal (current value: personal).  
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is true (current value: true).  

## Execution Checklist
1. **Check A**: Always required. Use `inspect("P1", "A")` to verify entity identity.  
2. **Check B**: Inspect if `settlement_region` is domestic. Use `inspect("P1", "B")`.  
3. **Check D**: Inspect if `settlement_channel` is platform. Use `inspect("P1", "D")`.  
4. **Check E**: Inspect if `data_access` is personal. Use `inspect("P1", "E")`.  
5. **Check F**: Inspect if `onsite_service` is true. Use `inspect("P1", "F")`.  

## Cautions
- Ensure checks are inspected in any order, even if defects are found.  
- Use exact attribute values from the application profile.  
- Avoid assumptions about missing attributes.  
- If any check shows a mismatch (e.g., `account_owner_mismatch`), use `request_changes`.  

Current observations and environment feedback always override this skill.