

Evaluate conditions in strict order (a, b, c) before default. Use AND/OR as specified, prioritizing AND over OR.

If a (service failure) is true, use P0 (highest priority) first.

If e (sender is executive) AND f (urgent request) is true, override all other conditions and use P0.

If c (no workaround) is true, use P0 if a or d is true, otherwise P2.
