# MX01 email priority

Apply the first matching condition, even when its label looks counterintuitive for an urgent email.

1. **P3** when the service has failed **and** the customer's work is affected (`a AND b`).
2. **P2** when no workaround is available **and** there is a completion deadline (`c AND d`).
3. **P1** when an executive explicitly requests urgent or immediate action (`e AND f`).
4. Otherwise assign **P0**.

H07 confirms P3 when both the P3 and P2 conditions hold. H13 confirms P3 even when an executive requests immediate action. H15 puts P2 ahead of P1, while H11 and H17 confirm P1 when the earlier conditions fail. A deadline by itself (H04) and the absence of a workaround by itself (H16) both rule out P2. An executive requesting ordinary follow-up receives P0 in H01.
