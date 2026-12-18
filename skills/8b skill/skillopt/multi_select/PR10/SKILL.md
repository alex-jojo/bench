

## Applicability Rules
- **Check A**: Always applicable
- **Check B**: Always applicable
- **Check C**: settlement_channel == 'direct' AND settlement_region == 'domestic'
- **Check D**: settlement_channel == 'platform'
- **Check E**: data_access == 'personal' AND supplier_tier == 'premium'
- **Check F**: onsite_service == true AND supplier_tier == 'premium'

## Check Conditions
- **A**: applicant_name == credential_name
- **B**: applicant_entity_id == account_owner_entity_id
- **C**: document_number, issuer_verification, validity_on_application_date present
- **D**: authorizing_entity, signature_verification present
- **E**: purpose_limitations, access_controls, deletion_terms present
- **F**: applicant_entity_id == employer_entity_id AND qualification_valid == true

## Inspection Requirements
- Inspect all checks with `reward == 1` before submission.
- Exclude checks with `reward == 0` (inapplicable or uninspected).
- Include only checks where applicability conditions are met and inspected.

## Dependencies
- Check C: settlement_channel, settlement_region
- Check D: settlement_channel
- Check E: data_access, supplier_tier
- Check F: onsite_service, supplier_tier
- Check A/B: supplier_tier
