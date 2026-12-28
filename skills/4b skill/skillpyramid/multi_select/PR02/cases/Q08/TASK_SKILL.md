# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine which checks apply and whether to approve or request changes.

## Possible Strategies
1. Inspect checks based on the five public attributes and their relationships.
2. Use the provided skills to determine applicability of each check.
3. Submit a report with findings for all applicable checks and a decision.

## Retrieved Lessons
- **Check B (Account ownership)**: Required when supplier_tier is premium (applies here).
- **Check D (Platform payment authorization)**: Required when settlement_channel is platform (applies here).
- **Check E (Data processing terms)**: Required when data_access is personal (applies here).
- **Check A (Entity identity)**: Always required (applies here).

## Execution Checklist
1. **Inspect Check A**: Entity identity. Compare applicant's name with credential. 
   - **Action**: `inspect("P1", "A")`
   - **Expected Finding**: "consistent" (no mismatch).
   - **Evidence ID**: "V1".

2. **Inspect Check B**: Account ownership. Compare account owner's entity ID with applicant's.
   - **Action**: `inspect("P1", "B")`
   - **Expected Finding**: "account_owner_mismatch" (defective).
   - **Evidence ID**: "V2".

3. **Inspect Check D**: Platform payment authorization. Check authorizing entity and signature.
   - **Action**: `inspect("P1", "D")`
   - **Expected Finding**: "consistent".
   - **Evidence ID**: "V3".

4. **Inspect Check E**: Data processing terms. Verify presence of purpose limitations, access controls, and deletion terms.
   - **Action**: `inspect("P1", "E")`
   - **Expected Finding**: "consistent".
   - **Evidence ID**: "V4".

## Cautions
- Ensure checks are based on the five public attributes.
- Do not assume checks are required based on names alone.
- Inspect all applicable checks even if defects are found.
- If any check shows inconsistency, request changes and include the defective check in the report.

Current observations and environment feedback always override this skill.