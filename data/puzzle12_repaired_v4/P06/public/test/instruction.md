Buttons with the same glyph share an unknown update rule.
Read the complete board from "before". Click the button named in "action" once and predict the complete resulting board.
The same action can have different effects in different states.
All cell changes belong to that one operation. Changed cells are not clicked again.
This question asks for one next state. It provides no goal board or exploration interface.
Read the nine cells in A B C D E F G H I order, left to right and top to bottom.
Return exactly one JSON object with the single key "next_state". Its value is a nine-character binary string, for example {"next_state":"000000000"}.
Each question has one independent submission.
