

## Priority Condition Evaluation Rules
Evaluate conditions in this strict order: 1) (d AND f) OR e → P0 2) (a AND b AND NOT c) → P0 3) (b AND c) → P1 4) d → P2. If all false, use default P3.

## Urgency Fact Clarification
- f is true only if the sender explicitly demands urgency (e.g., 'act immediately')
- f is false if the sender requests usual schedule adherence, even with deadlines or blocked work

## Deadline Handling
- d is true for any stated deadline (regardless of proximity)
- d alone does not trigger urgency unless paired with executive sender (e) in condition 1

## Default Label Protocol
Only apply P3 after confirming all conditions are false. Recheck condition 1 if deadline (d) and executive sender (e) are present but condition 1 was initially missed.
