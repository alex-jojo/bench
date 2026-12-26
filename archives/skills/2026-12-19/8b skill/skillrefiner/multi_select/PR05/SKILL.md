name: pr05-policy
version: 1.0
description: Complete supplier review tasks using the instance policy.

# Applicability Rules

## Check A (Entity identity)
Applies when applicant_name matches credential_name or data_access is anonymous.

## Check B (Account ownership)
Applies when supplier_tier is standard or premium.

## Check C (Direct settlement documents)
Applies when settlement_channel is direct.

## Check D (Platform payment authorization)
Applies when settlement_channel is platform.

## Check E (Data processing terms)
Applies when data_access is personal.

## Check F (Onsite staff credentials)
Applies when onsite_service is true.

# Procedure
1. Inspect all applicable checks based on the above conditions.
2. Submit findings and evidence IDs for all applicable checks.
3. Decide to approve or request changes based on findings.

# Decision Logic
- If any applicable check has defective material, request changes.
- If all applicable checks are valid, approve the application.