## Transition rules

Infer how the requested action changes the pre-action state by toggling the track between the button's assigned inspection pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). Only the inspection pair's track may be added/removed — all other tracks remain unchanged. The toggle logic follows: add the track if the pair is disconnected or indirectly connected, remove it if directly connected. Prioritize this strict inspection-pair enforcement over any deviations.

Supporting observations: Buttons consistently modify only their assigned pair's track when successful (Clusters 0/1), while failures stemmed from allowing unrelated track changes (Clusters 100-102).