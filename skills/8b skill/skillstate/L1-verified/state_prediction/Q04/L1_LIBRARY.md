# L1 Skill Library

## Q04-001

When the action is K1 and both red cards are in the left half (positions 1-3), the next state is obtained by rotating the last three elements left once, resulting in the permutation [0,1,2,4,5,3].

## Q04-002

When the two blue cards are split (one in the left half and one in the right half), the action K3 swaps positions 3 and 5. Otherwise, no change.

## Q04-003

When the action is K1 and the two red cards are split (one in the first three positions and one in the last three), the next state is formed by applying the permutation [0,1,3,4,5,2].

## Q04-004

When action K2 is applied, the next_state is formed by rotating positions 3-6 left by one, but this rule is contradicted by multiple counterexamples. The inspection color (green) does not directly influence the permutation. While the rotation pattern aligns with some transitions, discrepancies suggest unobserved variables or exceptions. The rule remains partially uncertain due to conflicting evidence, though the rotation mechanism is the most consistent explanation for positive examples. The update applies as described, with the caveat that its validity across all cases remains unverified due to counterexamples not conforming to the expected pattern.

## Q04-005

When the action is K3, the next_state is computed by applying the permutation [0,2,3,4,5,1] to the before state, moving the second card to position 1, the third to position 2, the fourth to position 3, the fifth to position 4, and the sixth to position 5, while leaving the first card unchanged. This rule applies unconditionally for K3, as all observed transitions exhibit this exact permutation regardless of the initial configuration of B cards.

## Q04-006

When action K2 is applied and both green cards are in the left half (positions 1-3), swap positions 2 and 4. Otherwise, leave the state unchanged. This rule matches all in_bucket examples where green cards are both left, producing the expected swaps. However, cross_feedback examples show contradictions when green cards are split or in the right half, as the state changes despite the condition not being met. The rule remains consistent with the observed positive cases but is invalidated by counterexamples where the condition is not satisfied. Uncertainty persists about whether the rule applies to untested scenarios, but the evidence supports this specific condition and update for the specified cases.

## Q04-007

When the action is K3 and both Blue cards are in the left half (positions 0-2), the next state is the permutation [2,0,1,3,4,5]. Otherwise, the rule is not specified.

## Q04-008

When the action is K2 and the green cards are split (one in the left half and one in the right half), the next state is obtained by applying the permutation [0,1,3,4,5,2]. When both green cards are in the right half (positions 4-6), the next state is obtained by applying the permutation [5,0,1,2,3,4].

## Q04-009

When the action is K1 and both red cards are in the second half (BOTH_RIGHT), the next state is obtained by swapping the first and last elements of the queue, leaving the middle four elements unchanged. This permutation is [5,1,2,3,4,0].","counts":{"consistent":12,"contradicted":0,"unknown":0},"in_bucket":[{"before":["B14","B12","G58","R88","R91","G48"],"action":"K1","prediction":["G48","B12","G58","R88","R91","B14"],"expected":["G48","B12","G58","R88","R91","B14"]},{"before":["G48","G58","B12","R91","B14","R88"],"action":"K1","prediction":["R88","G58","B12","R91","B14","G48"],"expected":["R88","G58","B12","R91","B14","G48"]},{"before":["G99","B59","B49","R35","R54","G25"],"action":"K1","prediction":["G25","B59","B49","R35","R54","G99"],"expected":["G25","B59","B49","R35","R54","G99"]},{"before":["B49","G25","B59","R35","R54","G99"],"action":"K1","prediction":["G99","G25","B59","R35","R54","B49"],"expected":["G99","G25","B59","R35","R54","B49"]},{"before":["B67","G20","B76","R33","R95","G10"],"action":"K1","prediction":["G10","G20","B76","R33","R95","B67"],"expected":["G10","G20","B76","R33","R95","B67"]},{"before":["B65","G44","G5","R18","B34","R82"],"action":"K1","prediction":["R82","G44","G5","R18","B34","B65"],"expected":["R82","G44","G5","R18","B34","B65"]},{"before":["B97","G24","B10","G17","R26","R48"],"action":"K1","prediction":["R48","G24","B10","G17","R26","B97"],"expected":["R48","G24","B10","G17","R26","B97"]},{"before":["B48","G59","B19","R19","G13","R85"],"action":"K1","prediction":["R85","G59","B19","R19","G13","B48"],"expected":["R85","G59","B19","R19","G13","B48"]},{"before":["B4","G39","G7","R55","R57","B24"],"action":"K1","prediction":["B24","G39","G7","R55","R57","B4"],"expected":["B24","G39","G7","R55","R57","B4"]},{"before":["B24","G39","G7","B4","R57","R55"],"action":"K1","prediction":["R55","G39","G7","B4","R57","B24"],"expected":["R55","G39","G7","B4","R57","B24"]},{"before":["G40","G69","B58","R21","R98","B42"],"action":"K1","prediction":["B42","G69","B58","R21","R98","G40"],"expected":["B42","G69","B58","R21","R98","G40"]},{"before":["B88","G46","G29","R58","B27","R44"],"action":"K1","prediction":["R44","G46","G29","R58","B27","B88"],"expected":["R44","G46","G29","R58","B27","B88"]}],"cross_counts":{"counterexample":1,"no_counterexample":25,"uncertain":0},"cross_feedback":[{"before":["R83","B23","R99","G27","G98","B98"],"action":"K1","next_state":["R83","B23","R99","G98","B98","G27"],"verdict":"counterexample","claim":"When the action is K1 and both red cards are in the second half (BOTH_RIGHT), the next state is obtained by swapping the first and last elements.","reason":"Before state has red cards in positions 1 and 3 (first half), not second half. Skill's rule applies only when both red cards are in second half, which is not met here."}]
