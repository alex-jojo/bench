

### Rule: Color-Based Rearrangement
If both cards of key's color are in positions 1-3:
  - Move them to positions 1 and 2
If both cards of key's color are in positions 4-6:
  - Move them to positions 4 and 5
If cards are split (one in 1-3, one in 4-6):
  - Move left card to position 3, right card to position 6

### Rule: Position Constraints
For key K1 (G):
  - Only apply rearrangement when both green cards are in same half
For key K2 (B):
  - Only apply rearrangement when both blue cards are in same half
For key K3 (R):
  - Only apply rearrangement when both red cards are in same half

### Rule: Action Effects
When applying rearrangement:
  - Do not move cards outside the same half
  - Maintain card identities in queue
  - Only swap positions of the two target cards

### State Transition
If action leaves queue unchanged:
  - Deduct 1 action from budget
If queue matches goal:
  - Award 1 reward and end attempt
