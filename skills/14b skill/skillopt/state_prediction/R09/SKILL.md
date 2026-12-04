

## Key Rule: Button presses toggle track presence
Each button press **adds** the track if it's absent, and **removes** it if present. This is a toggle operation, not a one-way addition.

## Key Rule: Always verify button-track mapping and current state
Before pressing a button, **confirm the assigned track pair** (e.g., K1=AB, K2=CD, K3=BE) and **check if the track is present**. This determines whether the press will add or remove it.

## Key Rule: Treat tracks as undirected
Tracks are undirected (AB = BA). Ensure no duplicate or conflicting track representations in the final map.

## Key Rule: Plan sequence based on goal state
Map required track changes (add/remove) to buttons. Execute presses in an order that directly achieves the goal without intermediate disruptions.
