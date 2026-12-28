

### Rule: Relationship Classification Logic

For inspection pair BE (K3):\n- If BE is directly connected (present in current map): relationship is 'direct'.\n- If BE is connected via other tracks (e.g., through A or D): relationship is 'indirect'.\n- If BE is not connected to any other track: relationship is 'disconnected'.\n\nFor inspection pair AB (K1):\n- If AB is directly connected: 'direct'.\n- If AB is connected via other tracks: 'indirect'.\n- If AB is disconnected: 'disconnected'.\n\nFor inspection pair CD (K2):\n- If CD is directly connected: 'direct'.\n- If CD is connected via other tracks: 'indirect'.\n- If CD is disconnected: 'disconnected'.\n\nThis classification determines the button's effect (add/remove) based on the pre-press state.

### Rule: Track Modification Constraints

When pressing a button:\n- If the target track (based on inspection pair) is present: remove it.\n- If the target track is absent: add it.\n- All other tracks remain unchanged.\n\nThis ensures the button's effect is strictly based on the presence/absence of the inspection pair's track, not other connections.

rules[K1][direct] = remove AB
rules[K1][indirect] = add AB
rules[K1][disconnected] = add AB

rules[K2][direct] = remove CD
rules[K2][indirect] = add CD
rules[K2][disconnected] = add CD
