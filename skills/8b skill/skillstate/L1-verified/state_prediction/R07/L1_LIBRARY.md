# L1 Skill Library

## R07-001

When the action is K1 and the before state does not include the track AB, pressing the button adds the track AC. This rule applies when AB is absent, ensuring AC is introduced regardless of other tracks present. However, if AC already exists, the button may remove other tracks, which is not covered by this rule. The rule is consistent with positive examples but may fail in cases where additional conditions are met, such as the presence of AC or other tracks, which are not accounted for in the current formulation.

## R07-002

When the action is K2 and the before state includes the track DE, the next state adds the track BE. Otherwise, the track remains unchanged.

## R07-003

When the action is K3 and the track BE is not present in the before state, the next state adds the BE track. If BE is already present, no change occurs.

## R07-004

When the before state contains the track AB, pressing K1 adds the track CE. Otherwise, the action has no effect. The rule applies only when AB is present, ensuring CE is added regardless of other tracks.

## R07-005

When the action is K3, the next state is the current state with the track DE added. This rule applies regardless of the before state, as all observed transitions show DE being added after K3 is pressed. The inspection pair BE is not directly relevant to the edit, which consistently targets DE.

## R07-006

When the before state contains the track BE, pressing K3 removes BE. Otherwise, the track remains unchanged.

## R07-007

When the action K2 is pressed, the track AD is removed if it exists. The condition is that AD is present in the before state. The rule applies when the inspection pair is CD, and the exact update is to remove AD, leaving all other tracks unchanged.

## R07-008

When the action is K1 and the before state includes BD, the next state is the before state with BD removed. Otherwise, the next state remains unchanged.

## R07-009

When the action is K2 and the current state includes the track CD, the next state is the current state with CD removed. All other cases are left open.
