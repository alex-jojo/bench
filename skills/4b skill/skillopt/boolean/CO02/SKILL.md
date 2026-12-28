

If (path starts with sdk/src/ and next directory is payments) OR (path starts with sdk/tests/ and next directory is payments) → label @example/payments

If path starts with sdk/tests/ → label @example/quality

If any directory component is generated → label @example/quality

If path contains 'models' → label @example/core
