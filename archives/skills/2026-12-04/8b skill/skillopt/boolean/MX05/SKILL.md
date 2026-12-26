

## Fact Detection Rules
1. **Service Failure (a)**: Look for explicit mentions of system/service failure, downtime, or unavailability
2. **Customer Impact (b)**: Identify statements about business disruption, blocked work, or operational stoppage
3. **Workaround Availability (c)**: Check for explicit confirmation of available solutions or alternatives
4. **Deadline (d)**: Detect specific dates/times with 'by', 'before', or 'must be completed' phrasing
5. **Executive Sender (e)**: Verify sender's role contains 'CEO', 'CFO', 'COO', or equivalent titles
6. **Urgent Request (f)**: Look for 'immediate', 'urgent', 'act now', or 'reply as soon as possible'

## Condition Evaluation Rules
1. Check for explicit urgent request (f) first - if true, assign P0
2. If no urgent request, check for deadline (d) - if true, assign P1
3. If no deadline, check executive sender (e) - if true, assign P1
4. If none, check for service failure (a) or business impact (b) - assign P2 if true, else P3

## Fact Mapping Clarification
- Deadline (d) always overrides non-urgent requests
- Executive sender (e) and deadline (d) both trigger P1
- Explicit urgency (f) always triggers P0 regardless of other factors

## Priority Rule 2
If (a AND b) AND NOT (c) → P0
(Service failure with business impact and no workaround)
