# L1 Skill Library

## PR05-001

Check C (Direct settlement documents) is applicable when settlement_region is overseas, regardless of settlement_channel. However, counterexamples show inconsistent applicability, with some cases where settlement_region is domestic or channel is direct still marked applicable (reward 1). The original condition (overseas + platform) is contradicted by multiple instances. Applicability depends on settlement_region being overseas, but exceptions exist. No clear rule emerges from the data, leaving uncertainty about exact conditions.

## PR05-002

The L1 skill identifies that check D (Platform payment authorization) is not applicable when the settlement_channel is 'direct', as evidenced by three historical cases (R02, R03, R14) where inspecting check D returned a reward of 0 despite varying settlement_region and onsite_service values. This suggests the check depends on the settlement_channel being 'platform' rather than 'direct'. The policy implies check D applies only when payments are processed through a platform, not directly, aligning with the observed non-applicability in all inspected cases with direct settlement channels.

## PR05-003

Check E (Data processing terms) is applicable only when data_access is 'personal', irrespective of other attributes. Observed cases show that when data_access is 'none' or 'anonymous', Check E is inapplicable (reward 0), while 'personal' data_access triggers applicability (reward 1). This aligns with the policy that Check E depends exclusively on data_access being 'personal'. The cross_feedback example confirms this, as a 'personal' data_access case resulted in a reward of 1, contradicting claims that Check E's applicability depends on supplier_tier. No other attributes influence Check E's applicability.

## PR05-004

The L1 skill identifies that check F (Onsite staff credentials) is inapplicable when onsite_service is false, as observed in all three cases (R02, R03, R18) where onsite_service was consistently false. This aligns with the policy that checks depend on at most two attributes, and since onsite_service is false, check F does not apply. Other checks like E (Data processing terms) are consistently applicable across data_access types (personal/anonymous), while checks B (Account ownership) and A (Entity identity) are always required. The reward 0 for check F in all cases confirms its non-applicability under these conditions.

## PR05-005

Check A (Entity identity) is always applicable and requires comparing the applicant's name with the credential name. The finding is 'consistent' if they match, leading to an 'approve' decision, or 'subject_identity_mismatch' if they differ, requiring 'request_changes'. This check is independent of other attributes like settlement_region, data_access, or supplier_tier, and is performed in all 20 historical cases with a reward of 1, indicating universal applicability.

## PR05-006

Check B (Account ownership) is always required and applicable, resulting in a reward of 1 if the applicant's entity ID matches the account owner's. The reward is 0 only if the finding is defective (mismatch) but the check is still applicable. Since the check is always required, the immediate reward is 1 unless evidence of a mismatch is found, which is not indicated in the provided observations.

## PR05-007

Check C (Direct settlement documents) is applicable if the settlement_channel is 'direct'. This is determined by the policy observed across historical records, where all instances with a 'direct' settlement_channel resulted in a reward of 1, indicating applicability. Other attributes like settlement_region, data_access, onsite_service, and supplier_tier do not influence the applicability of check C. The consistent pattern across 10 cases confirms this condition.

## PR05-008

Check D (Platform payment authorization) is always applicable when the settlement_channel is 'platform', regardless of settlement_region or supplier_tier. It requires verifying that the authorized_entity_id matches the applicant_entity_id and the signature is verified. In all 10 cases, this check was successfully applied with 'consistent' findings, indicating the authorizing entity and signature verification were valid. The reward for this check was consistently 1 across all instances, confirming its applicability whenever the payment channel is platform-based.

## PR05-009

Check E (Data processing terms) is applicable when the supplier's data_access is set to 'personal', as observed across all inspected cases. The presence of 'purpose_limitation', 'access_control', and 'deletion' terms in the material is consistently verified, leading to a 'consistent' finding. This check is always required when data_access is 'personal', regardless of other attributes like settlement_region or supplier_tier. No defects were found in this check across the cases, and it was rewarded in all instances where inspected.

## PR05-010

Check F (Onsite staff credentials) is applicable if and only if onsite_service is true. All 9 in_bucket examples with onsite_service: true received reward 1, while the cross_feedback example with onsite_service: false earned reward 0. No other attributes (settlement_region, settlement_channel, data_access, supplier_tier) influence applicability. The consistent 9/9 onsite_service: true across in_bucket cases establishes this as the sole determining factor. Uncertainty remains for cases where onsite_service is false, as no prior examples exist in the training data.
