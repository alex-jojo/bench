# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect each check (A-F) based on the five public attributes.
2. Verify findings using material evidence.
3. Submit a report with findings and decision.

## Retrieved Lessons
- Check E (Data processing terms) applies when `data_access` is personal.
- Check B (Account ownership) applies when `data_access` is personal and `supplier_tier` is standard.
- Check D (Platform payment authorization) applies when `settlement_channel` is platform.
- Check A (Entity identity) applies when `data_access` is personal.
- Check F (Onsite staff credentials) does not apply when `onsite_service` is false.

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - **Check ID**: A  
   - **Finding**: consistent (based on previous trajectory where names matched)  
   - **Evidence ID**: M1  

2. **Inspect Check B (Account Ownership)**  
   - **Check ID**: B  
   - **Finding**: consistent (based on previous trajectory where entity IDs matched)  
   - **Evidence ID**: M2  

3. **Inspect Check D (Platform Payment Authorization)**  
   - **Check ID**: D  
   - **Finding**: consistent (based on previous trajectory where authorization was verified)  
   - **Evidence ID**: M4  

4. **Inspect Check E (Data Processing Terms)**  
   - **Check ID**: E  
   - **Finding**: data_terms_missing (based on previous trajectory where deletion terms were missing)  
   - **Evidence ID**: M5  

## Cautions
- All applicable checks must be inspected even if defects are found.  
- Use the provided attributes to determine applicability.  
- Uninspected checks (e.g., Check C) are not labeled.  
- Repeated inspections do not confirm inapplicability.  

Current observations and environment feedback always override this skill.