# One-step state prediction

Cells with the same glyph share an update rule. Learn these rules from the recorded attempts.
You are given the entire current board and one button. Predict the entire board after clicking that button once.
All cell changes result from that one click. A changed cell does not trigger another click.
There is no goal board or exploration interface in this test, and you do not need to find a sequence of actions.

Read the cells from left to right and top to bottom in A B C D E F G H I order.
Submit one JSON object with a next_state string of nine 0/1 digits, for example {"next_state":"000000000"}.
You may include an optional string reason. Each question has one independent submission.
Submitting ends the question without revealing the correct answer or whether your prediction was correct.
