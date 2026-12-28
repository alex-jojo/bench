

rules[K1][direct] = remove AB
rules[K1][indirect] = add AE
rules[K1][disconnected] = add BC
rules[K2][direct] = remove CD
rules[K2][indirect] = add AD
rules[K2][disconnected] = add CD
rules[K3][direct] = remove BE
rules[K3][indirect] = add BC
rules[K3][disconnected] = add BE

The relationship classification depends on the inspection pair's track state: direct (track exists), indirect (track absent but connected via others), disconnected (no connection). Button presses only affect the inspection pair's track.

- If the button is pressed, the track between the two stations in the inspection pair is toggled (added if not present, removed if present).

If action is K1 and relationship is AB, toggle track AB. [K1][AB] -> toggle AB
