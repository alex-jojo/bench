# L1 Skill Library

## R09-001

When action K1 is pressed, if the inspection pair AB has an indirect relationship (no direct track but connected via other stations), the track AB is added. This is determined by checking that AB is not present in the before state and that A and B are connected through other stations (e.g., via C, D, or E), which is consistent across all observed transitions where K1 adds AB. The rule applies when the inspection pair is indirectly connected, and the edit is to add AB, leaving other tracks unchanged.

## R09-002

When action K2 is pressed, if the inspection pair CD has no direct track (i.e., the relationship is indirect or disconnected), then add track AC. This rule applies when the before state lacks the CD track, which is consistently observed in all transitions, leading to the addition of AC in the next state regardless of other existing tracks. However, counterexamples show that in some cases, BD is added instead of AC when CD is absent, indicating the rule may not universally apply or additional conditions may influence the outcome.

## R09-003

When the inspection pair CD is disconnected (i.e., no direct or indirect route between C and D), pressing K2 adds the track BD. This rule applies because all observed transitions involve adding BD precisely when C and D are disconnected in the before state, with no other tracks modified. Other cases remain undefined.

## R09-004

When action K3 is performed, if the track BE is not present in the current state and the inspection pair BE is disconnected (no route between B and E), then BE is added. The condition is that BE is absent and B-E are disconnected, not just indirectly connected. This rule distinguishes positive examples (where BE was added when disconnected) from counterexamples (where BE was not added when B-E were indirectly connected). The original rule incorrectly included indirect connections as valid conditions, but evidence shows that only true disconnection triggers the addition of BE.

## R09-005

When the inspection pair AB is directly connected (i.e., a track exists between A and B), pressing K1 adds the track DE. This rule is derived from the consistent observation that in all provided before states where AB is directly connected, the effect of pressing K1 is to add the track DE, regardless of other track configurations. The condition (AB being direct) is testable on the before state, and the operation (adding DE) is applied once, leaving all other tracks unchanged.

## R09-006

When the inspection pair for K3 (BE) is in an indirect relationship (connected via other stations), pressing K3 removes the track AD. This is observed in all transitions where AD is removed, and BE is connected indirectly through other stations, not directly. The rule applies when BE's relationship is indirect, targeting AD for removal, leaving other tracks unchanged.

## R09-007

When the inspection pair AB is disconnected, pressing K1 removes the track AE. This rule applies if the before state has no route between A and B, and the action K1 is performed, resulting in the removal of AE from the track map while all other tracks remain unchanged.

## R09-008

When the inspection pair for K3 (BE) is direct (BE present), pressing K3 removes the track BC. This rule applies only if BE exists in the before state; otherwise, no BC removal occurs. The counterexamples involve BE absent, where the rule does not apply, and unrelated changes (e.g., adding BE or removing AD) do not contradict the rule. The condition is strictly based on BE's presence, ensuring BC removal only when BE is direct.

## R09-009

When the inspection pair CD is present (i.e., there is a direct track between C and D), pressing K2 removes it. This is determined by observing that in all transitions where CD was present in the before state, it was removed in the next_state, while cases where CD was absent showed no change. The rule applies when the direct track CD exists, leading to its removal upon pressing K2.
