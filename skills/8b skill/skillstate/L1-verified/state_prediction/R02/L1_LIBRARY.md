# L1 Skill Library

## R02-001

Pressing K1 adds the track AB if it is not already present in the current state; otherwise, it leaves the track unchanged. The condition is that AB is absent from the before state, and the next state is the before state with AB added. If AB is present, it remains unchanged. The rule applies only when AB is absent and no other tracks are removed during the action. Counterexamples suggest additional constraints not explicitly defined in the task, such as dependencies on other tracks or states, which remain unobserved and unresolved. The skill rule is consistent with the majority of positive examples but cannot fully explain all observed outcomes due to unaccounted variables in the cross_feedback data.

## R02-002

When CD is disconnected, K2 adds BC; if directly connected, it removes BC. Indirect connections show uncertainty due to conflicting evidence. The action targets BC, with effect dependent on CD's state. Rule fits in_bucket examples but contradicted in cross_feedback, particularly when indirect connections involve unobserved track changes. The exact update depends on CD's relationship, but indirect cases remain unresolved. Action always affects BC, but effect (add/remove) varies with CD's state, not other tracks. Uncertainty persists for indirect connections due to inconsistent outcomes in cross examples.

## R02-003

When action K3 is pressed, if the track BE is not present in the current state, add it. Otherwise, leave tracks unchanged. However, in some cases, the addition of DE occurs instead of BE, suggesting an unobserved interaction or exception that cannot be determined from the given data.

## R02-004

When the action is K1, the next state is the current state with the track CD added, regardless of existing tracks. This rule applies because all observed transitions show that pressing K1 adds CD to the track list, indicating a direct addition of CD without dependency on the pre-press state of AB or other tracks.

## R02-005

When the action is K3, the next state is the before state with the track DE added. This rule applies unconditionally as all transitions show DE being added regardless of the initial track configuration, indicating the edit targets DE directly based on the inspection pair BE's association with the action.

## R02-006

When the action is K2, the track AD is removed. The condition is that the inspection pair is CD, and the action is K2. The next state is computed by removing the track AD from the before state, leaving all other tracks unchanged.

## R02-007

When the action is K3 and the track AE exists in the before state, the next state removes AE. This rule applies because K3's inspection pair BE is connected to E, and AE is the only track consistently removed across all transitions involving K3, indicating a direct removal of AE when present. However, the rule is contradicted by counterexamples where AE remains after K3 is pressed, suggesting exceptions or additional conditions not captured in the data.

## R02-008

When the action is K2 and the track CD is present, remove CD from the track map. Otherwise, leave the track map unchanged.

## R02-009

When the action is K1 and the track CE exists in the before state, the next state removes CE. Otherwise, the state remains unchanged.
