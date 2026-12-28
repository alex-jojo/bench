

If (path starts with sdk/src/ and directory after is payments) OR (path starts with sdk/tests/) OR (directory contains generated) -> label @example/payments. Else if (directory contains v2) -> label @example/sdk-tooling. Else label @example/core.

If path starts with sdk/tests/ and directory immediately after is payments → @example/payments

If path starts with sdk/src/ and directory immediately after is payments → @example/payments

If path contains v2 and models → @example/sdk-tooling
