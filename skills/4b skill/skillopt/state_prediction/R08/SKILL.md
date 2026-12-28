

rules[action][relationship] toggles the track between the inspection pair's stations. If the track exists, it is removed; if it does not, it is added.

rules[K1][direct] = remove AB
rules[K1][indirect] = add AB
rules[K1][disconnected] = add AB
rules[K2][direct] = remove CD
rules[K2][indirect] = add CD
rules[K2][disconnected] = add CD
rules[K3][direct] = remove BE
rules[K3][indirect] = add BE
rules[K3][disconnected] = add BE

The final track state must contain exactly the tracks specified in the goal array. Any track not in the goal array must be absent after all actions.
