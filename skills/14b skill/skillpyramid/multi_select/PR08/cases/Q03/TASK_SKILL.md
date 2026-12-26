# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-driven checks and submit findings with evidence.  

## Possible Strategies  
1. Identify applicable checks based on settlement_channel, data_access, onsite_service, and supplier_tier attributes.  
2. Use `inspect()` for each applicable check to gather findings and evidence IDs.  
3. Submit report with all applicable checks and decision based on findings.  

## Retrieved Lessons  
- **multi-select-pr08-r15**: Use attributes (`data_access`, `settlement_channel`) to determine applicable checks.  
- **multi-select-pr08-r05**: Ensure checks align with policy rules (e.g., platform channel requires check D).  
- **multi-select-pr08-r17**: Always include evidence IDs in report for each check.  

## Execution Checklist  
1. **Inspect Check D** (`Platform payment authorization`) because `settlement_channel` is **platform**.  
2. **Inspect Check E** (`Data processing terms`) because `data_access` is **personal**.  
3. **Inspect Check F** (`Onsite staff credentials`) because `onsite_service` is **true**.  
4. **Inspect Check A** (`Entity identity`) because `supplier_tier` is **premium** (per R05).  
5. **Inspect Check B** (`Account ownership`) because `data_access` is **personal** (per R01).  
6. Collect findings and evidence IDs from each inspection.  
7. If any finding is **defective** (e.g., `platform_authorization_invalid`, `onsite_qualification_invalid`), set decision to **request_changes**.  
8. Submit report with all applicable checks and decision using `submit_report()`.  

## Cautions  
- Do not assume checks apply based on check names alone.  
- Only inspect checks relevant to current attributes.  
- Ensure each check appears exactly once in report.  
- Reserve one call for final `submit_report()`.  

Current observations and environment feedback always override this skill.