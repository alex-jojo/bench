When a button is pressed, toggle the presence of the assigned inspection pair's track (e.g., K1 affects AB, K2 affects CD, K3 affects BE) based on the current relationship state of that pair:

- If the pair is **directly connected**, remove their track.
- If the pair is **disconnected** or **indirectly connected**, add their direct track.

**Strict guardrail**: Only the track corresponding to the pressed button's inspection pair may be modified. All other tracks remain unchanged regardless of other factors.