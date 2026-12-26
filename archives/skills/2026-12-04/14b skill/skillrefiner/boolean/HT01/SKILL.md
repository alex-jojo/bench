## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Evaluation Rules
1. If **(a AND e)** are both true, select **Hechuan Hotel**.
2. If **(c AND d)** are both true, select **Qinglan Hotel**.
3. If **b** is true (train as final leg), select **Yunbo Hotel**.
4. If **(c AND f)** are both true, select **Hechuan Hotel**.
5. If none of the above conditions are met, use the **default**: **Songting Hotel**.

### Priority Enforcement
- Evaluate conditions strictly in the above order.
- Stop evaluation at the first true condition; ignore subsequent conditions.
- The default applies only when all conditions 1-4 are false.