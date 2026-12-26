

## Button-Track Mapping
Each button corresponds to a specific track pair:
- K1: AB
- K2: CD
- K3: BE
Always verify the button's assigned pair before taking action.

## Relationship Classification
To classify a pair (X,Y):
1. Check if X-Y track exists (direct)
2. If not, check if X and Y are connected via other stations (indirect)
3. If no path exists, classify as disconnected
Use BFS/DFS to determine connectivity.

## Edit Policy Rules
For each button and relationship, apply the following:
- K1 (AB): Add if disconnected, remove if direct
- K2 (CD): Add if indirect, remove if disconnected
- K3 (BE): Add if indirect, remove if direct
These rules are fixed per instance.

## Execution Protocol
1. Identify button's assigned track pair
2. Classify relationship using connectivity check
3. Apply corresponding edit from policy rules
4. Verify the edit only affects the target pair
