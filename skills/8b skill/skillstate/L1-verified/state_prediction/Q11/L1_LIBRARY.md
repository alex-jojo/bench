# L1 Skill Library

## Q11-001

When the action is K1 and both red cards are in the left half (positions 1-3), the next state is obtained by rotating the last three elements left once, resulting in the permutation [0,1,2,4,5,3].

## Q11-002

When the two green cards are split (one in the left half and one in the right half), the action K2 swaps the cards at positions 3 and 5 (0-based indices).","counts":{"consistent":11,"contradicted":2,"unknown":0},"in_bucket":[{"before":["G13","R5","R89","B64","B58","G80"],"action":"K2","prediction":["G13","R5","R89","G80","B58","B64"],"expected":["G13","R5","R89","G80","B58","B64"]},{"before":["R80","G15","B51","B55","R40","G53"],"action":"K2","prediction":["R80","G15","B51","G53","R40","B55"],"expected":["R80","G15","B51","G53","R40","B55"]},{"before":["B81","B50","G40","R51","G35","R56"],"action":"K2","prediction":["B81","B50","G40","R56","G35","R51"],"expected":["B81","B50","G40","R56","G35","R51"]},{"before":["R56","B50","G40","B81","G35","R51"],"action":"K2","prediction":["R56","B50","G40","R51","G35","B81"],"expected":["R56","B50","G40","R51","G35","B81"]},{"before":["G40","B50","R51","G35","B81","R56"],"action":"K2","prediction":["G40","B50","R51","R56","B81","G35"],"expected":["G40","B50","R51","R56","B81","G35"]},{"before":["B68","R69","G38","R12","G71","B61"],"action":"K2","prediction":["B68","R69","G38","B61","G71","R12"],"expected":["B68","R69","G38","B61","G71","R12"]},{"before":["G15","B55","R80","B51","G53","R40"],"action":"K2","prediction":["G15","B55","R80","R40","G53","B51"],"expected":["G15","B55","R80","R40","G53","B51"]},{"before":["G56","R24","R93","G85","B90","B54"],"action":"K2","prediction":["G56","R24","R93","B54","B90","G85"],"expected":["G56","R24","R93","B54","B90","G85"]},{"before":["B34","R32","G26","R28","G18","B59"],"action":"K2","prediction":["B34","R32","G26","B59","G18","R28"],"expected":["B34","R32","G26","B59","G18","R28"]},{"before":["B31","R19","G65","B33","G1","R92"],"action":"K2","prediction":["B31","R19","G65","R92","G1","B33"],"expected":["B31","R19","G65","R92","G1","B33"]},{"before":["B4","B18","G23","R90","G43","R21"],"action":"K2","prediction":["B4","B18","G23","R21","G43","R90"],"expected":["B4","B18","G23","R21","G43","R90"]},{"before":["R26","G63","R44","B92","G76","B57"],"action":"K2","prediction":["R26","G63","R44","B57","G76","B92"],"expected":["R26","G63","R44","B57","G76","B92"]},{"before":["R95","B47","G73","G99","B63","R37"],"action":"K2","prediction":["R95","B47","G73","R37","B63","G99"],"expected":["R95","B47","G73","R37","B63","G99"]}],"cross_counts":{"counterexample":0,"no_counterexample":12,"uncertain":4},"cross_feedback":[{"before":["B63","R37","R95","B47","G73","G99"],"action":"K2","next_state":["R37","R95","B47","G73","G99","B63"],"verdict":"uncertain","claim":"No testable claim","reason":"Skill's condition (split green cards) not met in 'before' state; claim's applicability depends on unverified scenario."},{"before":["R66","B8","R22","G79","B37","G2"],"action":"K2","next_state":["B8","R22","G79","B37","G2","R66"],"verdict":"uncertain","claim":"No testable claim","reason":"Skill's condition (split green cards) not met in 'before' state; claim's applicability depends on unverified scenario."},{"before":["G71","G38","B61","B68","R12","R69"],"action":"K2","next_state":["R69","G71","G38","B61","B68","R12"],"verdict":"uncertain","claim":"No testable claim","reason":"Skill's condition (split green cards) not met in 'before' state; claim's applicability depends on unverified scenario."},{"before":["G23","R90","G43","B4","R21","B18"],"action":"K2","next_state":["B18","G23","R90","G43","B4","R21"],"verdict":"uncertain","claim":"No testable claim","reason":"Skill's condition (split green cards) not met in 'before' state; claim's applicability depends on unverified scenario."}]}

## Q11-003

When the action is K3 and both blue cards are in positions 4-6 (right half), apply the permutation [0,1,5,3,4,2] to rearrange the queue. The initial rule incorrectly specified positions 3-5 instead of 4-6, leading to contradictions in cross-feedback examples where blue cards were not both in the right half. The permutation remains valid for cases meeting the corrected condition, but outcomes for unobserved cases remain uncertain. The rule separates valid applications from invalid ones by strictly enforcing the right-half requirement for blue cards.

## Q11-004

When the action is K3, the next_state is derived by applying the permutation [0,2,3,4,5,1] to the before state, moving the element at position 1 to the end and shifting others left.

## Q11-005

When the action is K1, the next_state is obtained by swapping the cards at positions 2 and 5 in the before state.

## Q11-006

When the action is K2, the next state is obtained by rotating the queue left by one position. This is determined by the permutation [1,2,3,4,5,0], which shifts each card to the left by one while moving the first card to the end. The condition is solely the action being K2, as all observed transitions follow this consistent rearrangement regardless of card colors or positions. However, some counterexamples suggest inconsistencies, leaving unobserved cases open. The rule separates the positive examples from the counterexamples by the consistent left rotation pattern observed in the in_bucket data, while acknowledging discrepancies in cross_feedback cases that remain unexplained.

## Q11-007

When the red cards are split (one in the first three positions and one in the last three), the action K1 rearranges the first three elements of the queue by rotating them left by two positions, resulting in the permutation [2,0,1,3,4,5].

## Q11-008

When the action is K3 and both blue cards are in the first three positions (BOTH_LEFT), the next state is obtained by swapping the elements at positions 0 and 3, leaving other positions unchanged.

## Q11-009

When the action is K2 and both green cards are in the left half (positions 1-3), the next_state is a permutation where the last element moves to the front, and the rest shift right. This rule consistently applies to the positive examples, though counterexamples show rotation can occur even when the green cards are split or in the right half. The skill's rule remains valid for the observed cases where both greens are in the left half, but other configurations may also trigger the same rotation effect, leaving those scenarios unobserved. The condition is specific to the stated scenario, with no evidence of exceptions within the provided data.
