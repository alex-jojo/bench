

Evaluate conditions in strict order: a → b → c. If none true, use default. Always check all three conditions before default.

For 'service failure' (a): explicitly confirm 'internal processing service has failed' in body text.

For 'urgent request' (f): flag if email contains 'urgent', 'immediately', 'act now', or 'follow the usual schedule' (which negates urgency).

If e (sender is executive) is true, condition 1 is true and priority is P0
