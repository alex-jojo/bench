# L1 Skill Library

## R01-001

When the action is K2 and the inspection pair CD is in an indirect relationship (i.e., C and D are not directly connected but connected through other stations), the track AD is added to the map. This rule applies consistently across all observed transitions where the before state satisfies the indirect relationship condition for CD, regardless of other existing tracks.

## R01-002

When the action K1 is pressed, if the inspection pair AB is disconnected (i.e., no route exists between A and B), the track AE is added to the map. This rule applies when the before state shows A and B are disconnected, and the effect is to add AE while preserving all other tracks. The condition is testable by checking if A and B are disconnected in the before state, and the operation is to add AE regardless of other existing tracks.

## R01-003

When action K2 is pressed, if the inspection pair CD is disconnected (i.e., no route exists between C and D), then add track BC. This rule applies because all observed transitions involve adding BC when CD is disconnected, and no other changes occur. The condition checks whether C and D are disconnected in the before state, and the edit adds BC if it is not already present, leaving other tracks unchanged.

## R01-004

When action K3 is pressed, the track BE is toggled—added if absent, removed if present. The next state includes all tracks from before, with BE added or removed accordingly, and no other changes.

## R01-005

When the action is K1, if the inspection pair AB has a direct relationship (track AB exists) in the before state, it is removed; otherwise, the track AE is added. The condition is the relationship between A and B (direct, indirect, or disconnected), and the effect is either removing AB or adding AE. Counterexamples show that when AB is disconnected, AE is added, which aligns with the rule, but other tracks may be altered when AB is absent, suggesting the rule may not fully account for all scenarios.

## R01-006

When action K2 is pressed, if the inspection pair CD is directly connected (track CD exists in the before state), then remove track AC. This is observed in all transitions where pressing K2 removes AC, which occurs only when CD is present as a direct track. The edit targets AC regardless of other tracks, and all other tracks remain unchanged. The counterexample does not contradict this rule because the before state lacked CD, so the condition was not met, and the action's effect (adding BC) is unrelated to the rule's specific condition.

## R01-007

When action K3 is pressed, if the track BE exists in the before state, it is removed; otherwise, the state remains unchanged. This is determined by checking if BE is present in the before state's track list, and if so, removing it from the next state while preserving all other tracks.

## R01-008

When the action K1 is pressed, the track CD is removed from the map if and only if CD exists in the before state, regardless of the inspection pair AB's relationship. This is supported by positive examples where CD is removed when present, but contradicted by counterexamples where CD remains despite being present. The initial rule linking AB's disconnection to CD removal is invalid, as counterexamples show CD may persist even when AB is disconnected or connected. The exact condition remains uncertain due to conflicting evidence.

## R01-009

When the action K3 is pressed, it removes the track DE if the inspection pair BE is in an indirect relationship (i.e., B and E are connected via other stations but not directly). This is observed in all provided transitions where DE is removed after the action, and the before states consistently show BE as indirectly connected through other tracks like BD/DE or BC/CD/CE. Counterexamples where BE is directly connected or disconnected do not meet the required condition, and thus the rule does not apply, leaving those cases unobserved.
