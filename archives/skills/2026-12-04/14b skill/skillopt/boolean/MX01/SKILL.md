

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: Condition 1 → Condition 2 → Condition 3 → Default. The first true condition determines the priority, regardless of other facts.

## Logical Operator Precedence
When parsing conditions, evaluate AND operations before OR operations. Parentheses override this precedence explicitly.

## Deadline Handling
A stated deadline (d) alone does not guarantee high priority. It must be evaluated within the condition structure, not as an independent factor.

## Urgency Flag (f) Rules
The sender explicitly asks for urgent action **only** if they request immediate action. A request to 'follow the usual schedule' **negates** urgency (f = false), even with deadlines or blocked work.
