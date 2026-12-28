# L1 Skill Library

## R04-001

The action 'K1' adds the track AB to the map if it is not already present in the before state. The rule is triggered when the inspection pair AB is not directly connected (i.e., AB is absent in the track list), resulting in the addition of AB to the track list in the next state.

## R04-002

The action K3 (BE) adds the track AC when the stations B and E are indirectly connected. If the relationship between BE is indirect, the edit adds AC; otherwise, it leaves tracks unchanged. The rule is triggered by the indirect connection status of BE, adding AC to direct their link. However, the rule is inconsistently applied in cross-feedback cases, where BE's status does not align with the observed track changes. The correct condition is that AC is added when BE is indirectly connected, and tracks remain unchanged otherwise, despite some counterexamples suggesting otherwise. The rule must be validated against all states, including those where BE is directly connected or disconnected, but the skill's original claim remains the primary condition.

## R04-003

The action K2 adds the track CD to the map if the stations C and D are disconnected (no direct track exists between them). The rule checks the relationship of the inspection pair CD before the press: if it is disconnected, CD is added; otherwise, no change occurs. However, the rule is inconsistently applied in some cases, as counterexamples show CD being removed when it is already present, violating the intended behavior. The correct condition is that K2 adds CD only when C and D are disconnected, and does not modify existing tracks. The update is to add CD if disconnected, otherwise no change. The rule must be strictly enforced to avoid modifying existing tracks, even when the inspection pair is present.

## R04-004

The action K1 adds the track CE if, in the before state, stations C and E are connected through existing tracks (directly or indirectly). When this condition is met, CE is added to the map; otherwise, no change occurs.

## R04-005

When action K3 is performed, if stations B and E are disconnected in the current state, the track DE is added to the map. All other tracks remain unchanged. If B and E are connected, no track is added or removed for K3. The rule strictly applies only to DE when BE is disconnected; modifications to other tracks (e.g., adding AC, removing BE) are exceptions not covered by this rule.

## R04-006

When action K2 (CD) is pressed, if the relationship between CD is direct, remove the track AB. The next state is computed by removing AB from the current state's tracks, preserving all other tracks.

## R04-007

When the action is K1 (for stations AB), the relationship between A and B is direct, and the edit is to remove the track AD. This is determined by checking if AB exists directly, and if so, AD is removed. The rule is: if the relationship between A and B is direct, remove AD; otherwise, no change.

## R04-008

The action K2 (CD) removes the track BD when the inspection pair CD is indirectly connected through other stations, as determined by the presence of an intermediate track (like BD) in the before state.

## R04-009

The action 'K3' removes the track 'BE' if it exists in the before state. The rule is triggered when the action is K3 and 'BE' is present in the before state, resulting in the removal of 'BE' from the track map.
