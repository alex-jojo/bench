# L1 Skill Library

## PR02-001

The L1 skill for this bucket determines the applicability of each check based on the supplier's attributes. Check C (Direct settlement documents) is always applicable, as it was inspected in all cases regardless of settlement_channel or data_access values. Other checks (A, B, D, E, F) depend on combinations of attributes: Check A (Entity identity) applies when data_access is 'none' or 'personal'; Check B (Account ownership) applies when supplier_tier is 'premium'; Check D (Platform payment authorization) applies when settlement_channel is 'platform'; Check E (Data processing terms) applies when data_access is 'personal'; and Check F (Onsite staff credentials) applies when onsite_service is false. These conditions are derived from the observed patterns in the historical records, where each check's applicability aligns with specific attribute combinations across the 5 member cases.

## PR02-002

The L1 skill for this bucket involves evaluating supplier applications by inspecting checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Checks are applicable according to at most two of these attributes. For example, Check C (Direct settlement documents) is applicable when settlement_channel is 'direct', Check D (Platform payment authorization) is applicable when settlement_channel is 'platform', Check E (Data processing terms) is applicable when data_access is 'personal' or 'anonymous', and Check F (Onsite staff credentials) is applicable when onsite_service is 'true'. Checks A and B (Entity identity and Account ownership) are applicable based on combinations of data_access and supplier_tier. Each check is evaluated independently, and findings are documented with evidence IDs. The review process ensures all applicable checks are completed, with decisions to approve or request changes based on findings.

## PR02-003

The L1 skill defines check applicability based on supplier attributes. Check A applies when supplier_name matches credential name. Check B applies when account_owner_entity_id matches applicant_entity_id. Check C applies when settlement_region is domestic and settlement_channel is direct. Check D applies when settlement_channel is platform and authorization entity is verified. Check E applies when data_access is not 'none' and data_processing_terms_present is confirmed. Check F applies when onsite_service is true and credential validity is confirmed. Applicability depends on up to two attributes, with terms presence requiring explicit evidence. Uncertainty arises when terms presence is unconfirmed, even if data_access is not 'none'.

## PR02-004

The L1 skill defines checks based on supplier attributes. Check A (Entity identity) is always required as it depends on the supplier's name and credential name. Check B (Account ownership) is always required as it depends on entity IDs. Check C (Direct settlement documents) is required when settlement_channel is 'direct'. Check D (Platform payment authorization) is required when settlement_channel is 'platform'. Check E (Data processing terms) is required when data_access is 'personal'. Check F (Onsite staff credentials) is required when onsite_service is 'true'. These conditions are validated by historical evidence, with Check F consistently required when onsite_service is 'true' (reward 1 in counterexamples). While some cases show ambiguity due to incomplete evidence, the skill's conditions align with observed applicability based on attributes.

## PR02-005

The L1 skill for this bucket involves evaluating supplier applications by applying checks based on five public attributes. Check A (Entity identity) is always applicable, as it compares applicant and credential names regardless of attributes. Check B depends on data_access and supplier_tier, Check C on settlement_channel, Check D on settlement_channel, Check E on data_access, and Check F on onsite_service. Each check is evaluated independently. The error occurred because the previous rule incorrectly predicted 0 for Check A when it should be 1, as Check A is always applicable. The corrected rule ensures Check A is always applicable, leading to a reward of 1 for consistent findings.

## PR02-006

The analysis of the supplier application data reveals that checks B (Account ownership) and A (Entity identity) are consistently applicable across all cases, as they depend on entity IDs and names that are always present. Checks C (Direct settlement documents), D (Platform payment authorization), E (Data processing terms), and F (Onsite staff credentials) are conditionally applicable based on specific attributes: C applies when settlement_channel is 'direct', D when it's 'platform', E when data_access is 'anonymous' or 'personal', and F when onsite_service is 'true'. These findings align with the policy that each check is determined by at most two attributes, ensuring systematic validation against the application's profile.

## PR02-007

Check C (Direct settlement documents) is required only when settlement_channel is 'direct', as evidenced by the counterexample where 'platform' channel resulted in reward 0. Check D (Platform payment authorization) is required when settlement_channel is 'platform', contradicting the original claim of irrelevance. Check E (Data processing terms) is required when data_access is 'personal' or 'anonymous', aligning with consistent cases. Check F (Onsite staff credentials) is required when onsite_service is 'true', as verified by applicable findings. Checks A (Entity identity) and B (Account ownership) are always required, though their findings vary. The policy hinges on attribute-specific conditions, with exceptions validated by counterexamples.

## PR02-008

The check 'D: Platform payment authorization' is always required, as it was successfully inspected in all 7 cases with consistent findings. Other checks (A, B, C, E, F) depend on specific attributes: 'data_access' (anonymous/personal), 'onsite_service' (true/false), and 'supplier_tier' (premium/standard). For example, 'F: Onsite staff credentials' applies only when 'onsite_service' is true, while 'E: Data processing terms' requires 'data_access' to include purpose limitations and deletion terms. However, 'D' is universally applicable across all cases due to the fixed policy, as evidenced by its consistent reward of 1 in every inspection.

## PR02-009

The 'E' check (Data processing terms) is required if and only if the supplier's data_access is 'personal', as this ensures purpose limitations, access controls, and deletion terms are all present. This condition is consistently applied across all applications where data_access is 'personal', regardless of other attributes like settlement_region, settlement_channel, onsite_service, or supplier_tier. When data_access is 'anonymous' or 'none', the check is not required. The check's applicability is strictly determined by the presence of 'personal' data access, with no dependency on other attributes. Outcomes vary based on whether the three required terms are fully present, but the check itself is always triggered when data_access is 'personal'.

## PR02-010

The L1 skill for this bucket involves evaluating the 'Onsite staff credentials' check (F) as applicable only when onsite_service is true and supplier_tier is premium. The outcome of check F determines the decision: 'consistent' findings lead to 'approve', while 'onsite_qualification_invalid' results in 'request_changes'. Other checks (A, B, D, E) are conditionally applied based on attributes like data_access and account ownership, with decisions influenced by their findings. The policy ensures that all checks are inspected regardless of prior outcomes, and the final decision is 'approve' only if all checks are consistently valid; otherwise, 'request_changes' is issued. However, check F is not mandatory if onsite_service is false or supplier_tier is not premium, as evidenced by counterexamples where onsite_service was false or supplier_tier was standard and the check was inapplicable (reward 0).
