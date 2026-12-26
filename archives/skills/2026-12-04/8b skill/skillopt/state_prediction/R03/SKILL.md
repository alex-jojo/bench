

## Check pair connectivity classification before any action
1. For the current key's station pair, determine if they are direct, indirect, or disconnected
2. Only proceed with action if classification matches required relationship

## Track Modification Strategy
1. When pressing button for (X,Y):
2. If relationship is 'disconnected': add track X-Y
3. If relationship is 'direct': remove track X-Y
4. If relationship is 'indirect': do not modify track
5. Always verify state changes after modification

## Button Action Alignment
When pressing a button, ensure the action corresponds to the inspection pair's station relationship, not arbitrary track names.

## Verify state changes before repeating actions
1. After each key press, compare the resulting track set with the goal
2. If no progress is made toward the goal, abandon the current key and select a new one
