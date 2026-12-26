# L1 Skill Library

## R08-001

When the inspection pair AB is not present in the before state, pressing K1 adds the track AB. This applies regardless of indirect connections or disconnection. However, counterexamples show that pressing K1 sometimes adds CE instead of AB, indicating the rule may depend on additional factors not captured in the initial hypothesis, such as the presence of other tracks or unobserved conditions. The core rule remains valid for cases where AB is absent and AB is added, but exceptions require further investigation.

## R08-002

When the inspection pair CD is directly connected (i.e., CD is present in the before state), pressing K2 adds the track AC. This rule is consistent across all 14 observed transitions where CD exists in the before state, with AC added regardless of other tracks. The absence of CD in the before state (e.g., in cross_feedback examples) does not trigger this rule, leaving such cases unobserved. No contradictions were found, and the effect (AC addition) occurs predictably whenever the condition (CD presence) is met, confirming the rule's validity for these scenarios.

## R08-003

When the action is K3 and the inspection pair BE is disconnected (no direct track between B and E), pressing the button adds the track CD. This is observed in all transitions where K3 is pressed, as the before states consistently lack a direct BE track, and the effect is the addition of CD, indicating that the condition for the rule is the absence of a direct BE connection, triggering the addition of CD regardless of other track configurations.

## R08-004

When the action K1 is pressed, if the inspection pair AB is disconnected (i.e., no route exists between A and B), the track CE is added to the map. This rule applies when the before state has no connection between A and B, and the effect is to add CE regardless of other tracks, as observed in all provided transitions where AB was disconnected and CE was added. Other cases are not specified here.

## R08-005

When the inspection pair for action K2 (CD) is disconnected (no direct track between C and D) and the track DE is absent in the before state, pressing K2 adds DE. This rule aligns with positive examples where CD was disconnected and DE absent, leading to DE's addition. Counterexamples show inconsistencies when CD is connected (directly or indirectly) or DE is already present, invalidating the rule's conditions. Uncertainties remain about whether indirect CD connections (e.g., C-B-D) or other unobserved factors influence the outcome, leaving some cases unclassified.

## R08-006

When the inspection pair for K3 (BE) is disconnected in the before state, pressing K3 removes the track AD. This is determined by verifying that B and E have no route connecting them (disconnected) in the before state. If disconnected, AD is removed; otherwise, no change occurs. Counterexamples show AD is sometimes removed when BE is connected, violating this rule, but the skill applies only when BE is genuinely disconnected.

## R08-007

When the action is K2 and the relationship between C and D is indirect (no direct track but connected via other stations), the track BC is removed. This applies only if C and D are not directly connected (e.g., CD is absent) but have an indirect path (e.g., via B or E). Counterexamples show that BC removal fails when C-D are directly connected (CD present) or when BC is not present. The rule excludes cases where C-D are disconnected or directly linked, ensuring BC removal occurs only under indirect connectivity.

## R08-008

When the inspection pair AB is in a direct relationship (track AB exists), pressing K1 removes the track BD if it is present. This rule applies consistently across all observed transitions where BD is removed after K1 is pressed, regardless of other tracks in the state. Counterexamples where BD remains or AB is not direct do not violate the rule, as the condition (AB direct) is unmet in those cases, making the rule inapplicable. The rule’s effect is confined to removing BD when AB is direct, with no other dependencies or exceptions observed.

## R08-009

When the action K3 is performed, if the track BE exists in the current state, it is removed; otherwise, the state may remain unchanged or other tracks may be modified. This rule holds for cases where BE is present (14 consistent examples), but counterexamples (26) show that when BE is absent, other tracks (e.g., CD, AD) are sometimes added or removed. The condition separating the groups is the presence of BE: when BE exists, its removal is deterministic; when absent, the effect on other tracks remains uncertain, as no consistent pattern emerges from the data.
