# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on attribute-driven check applicability and material consistency validation.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical trajectories
2. Execute inspections in parallel for all applicable checks
3. Aggregate findings and evidence IDs
4. Make final decision based on material consistency

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel is platform (R09, R17)
- Check F (Onsite staff credentials) applies when onsite_service is true (R09, R13)
- Check E (Data processing terms) does not apply when data_access is none (R15, R14)
- Check A (Entity identity) may apply when supplier_tier is standard (R15)
- Check B (Account ownership) may apply when settlement_region is overseas (R15)
- Check C (Direct settlement documents) applies only when settlement_channel is direct (R14)

## Execution Checklist
1. **Attribute Analysis**:
   - settlement_channel = platform → inspect Check D
   - onsite_service = true → inspect Check F
   - data_access = none → skip Check E
   - supplier_tier = standard → inspect Check A
   - settlement_region = domestic → skip Check B
   - settlement_channel ≠ direct → skip Check C

2. **Inspection Workflow**:
   - Call `inspect(application_id, "D")` for platform settlement channel
   - Call `inspect(application_id, "F")` for onsite service requirement
   - Call `inspect(application_id, "A")` for standard tier application
   - Skip Check B (domestic region) and Check C (non-direct channel)
   - Skip Check E (data_access = none)

3. **Report Compilation**:
   - Include findings from applicable checks (A, D, F)
   - Use evidence IDs from inspection results
   - If any finding is defective (e.g., platform_authorization_invalid), submit `request_changes`
   - If all findings are consistent, submit `approve`

## Cautions
- Do not assume check applicability from attribute names alone
- Platform channel (D) requires explicit authorization verification
- Data_access:none may exempt from data terms checks (E)
- Onsite_service:true mandates credential verification (F)
- Single-trajectory rules may not generalize across all applications

Current observations and environment feedback always override this skill.