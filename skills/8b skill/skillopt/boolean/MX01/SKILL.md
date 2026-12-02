

## Condition Priority Rules
1. Check for service failure (a) first - this always triggers P0
2. If no service failure, check if sender is executive (e) - triggers P1
3. If no executive, check for deadline (d) or urgent request (f) - triggers P1
4. If none, check for business impact (b) or no workaround (c) - triggers P2
5. Default to P3 if all conditions fail

## Fact Mapping Guide
- Service failure: Look for 'failed' in technical team confirmation
- Business impact: Check if customer work is blocked or affected
- No workaround: Verify explicit statement about no workaround
- Deadline: Identify specific date/time requirements
- Urgent request: Detect 'immediate', 'urgent', or 'act now' language
- Executive: Confirm sender role is VP+, C-level, or equivalent

If the email states a deadline (d) and no service failure, assign P0. If urgent request (f) and customer impact (b) are both present, assign P1. If sender is executive (e) or explicitly requests urgent action (f), assign P2.
