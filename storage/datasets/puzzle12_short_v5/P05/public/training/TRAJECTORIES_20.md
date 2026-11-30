# P05 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g1] C[g2] D[g3] E[g3] F[g1] G[g2] H[g1] I[g3]

## H01

Start 111010010. Goal 110110001. Budget 7.

- 111010010 click E gives 111001010.
- 111001010 click G gives 111001110.
- 111001110 click C gives 110001110.
- 110001110 click G gives 110001010.
- 110001010 click F gives 110000011.
- 110000011 click D gives 110110011.
- 110110011 click H gives 110110001.

Terminal reward 1.

## H02

Start 011100000. Goal 101011010. Budget 5.

- 011100000 click I gives 011100001.
- 011100001 click C gives 010100001.
- 010100001 click B gives 000110001.
- 000110001 click D gives 000000001.
- 000000001 click E gives 000011001.

Terminal reward 0.

## H03

Start 100000001. Goal 001101000. Budget 5.

- 100000001 click A gives 000000001.
- 000000001 click D gives 000110001.
- 000110001 click C gives 001110001.
- 001110001 click E gives 001101001.
- 001101001 click I gives 001101000.

Terminal reward 1.

## H04

Start 010011001. Goal 100100000. Budget 7.

- 010011001 click E gives 010000001.
- 010000001 click G gives 010000101.
- 010000101 click F gives 010001100.
- 010001100 click E gives 010010100.
- 010010100 click G gives 010010000.
- 010010000 click C gives 011010000.
- 011010000 click E gives 011001000.

Terminal reward 0.

## H05

Start 000101101. Goal 100000001. Budget 6.

- 000101101 click C gives 001101101.
- 001101101 click D gives 001011101.
- 001011101 click E gives 001000101.
- 001000101 click C gives 000000101.
- 000000101 click A gives 100000101.
- 100000101 click G gives 100000001.

Terminal reward 1.

## H06

Start 011011101. Goal 001111110. Budget 4.

- 011011101 click D gives 011101101.
- 011101101 click B gives 001111101.
- 001111101 click I gives 001111100.
- 001111100 click H gives 001111110.

Terminal reward 1.

## H07

Start 100110110. Goal 010011110. Budget 7.

- 100110110 click F gives 100111111.
- 100111111 click A gives 000111111.
- 000111111 click I gives 000111110.
- 000111110 click C gives 001111110.
- 001111110 click B gives 011101110.
- 011101110 click C gives 010101110.
- 010101110 click D gives 010011110.

Terminal reward 1.

## H08

Start 100111010. Goal 000100101. Budget 5.

- 100111010 click E gives 100100010.
- 100100010 click A gives 000100010.
- 000100010 click H gives 000100000.
- 000100000 click I gives 000100001.
- 000100001 click G gives 000100101.

Terminal reward 1.

## H09

Start 110100011. Goal 100001000. Budget 6.

- 110100011 click C gives 111100011.
- 111100011 click H gives 111100001.
- 111100001 click C gives 110100001.
- 110100001 click B gives 100110001.
- 100110001 click F gives 100111000.
- 100111000 click D gives 100001000.

Terminal reward 1.

## H10

Start 101100110. Goal 001101010. Budget 4.

- 101100110 click G gives 101100010.
- 101100010 click A gives 001100010.
- 001100010 click F gives 001101011.
- 001101011 click I gives 001101010.

Terminal reward 1.

## H11

Start 111101111. Goal 101001010. Budget 8.

- 111101111 click B gives 101111111.
- 101111111 click F gives 101110110.
- 101110110 click G gives 101110010.
- 101110010 click D gives 101000010.
- 101000010 click G gives 101000110.
- 101000110 click I gives 101000111.
- 101000111 click G gives 101000011.
- 101000011 click F gives 101001010.

Terminal reward 1.

## H12

Start 111100000. Goal 010000101. Budget 6.

- 111100000 click A gives 011100000.
- 011100000 click I gives 011100001.
- 011100001 click B gives 001110001.
- 001110001 click D gives 001000001.
- 001000001 click I gives 001000000.
- 001000000 click C gives 000000000.

Terminal reward 0.

## H13

Start 100100000. Goal 101110110. Budget 8.

- 100100000 click G gives 100100100.
- 100100100 click D gives 100010100.
- 100010100 click G gives 100010000.
- 100010000 click A gives 000010000.
- 000010000 click B gives 010000000.
- 010000000 click H gives 010000010.
- 010000010 click G gives 010000110.
- 010000110 click A gives 110000110.

Terminal reward 0.

## H14

Start 110110101. Goal 100110001. Budget 7.

- 110110101 click E gives 110101101.
- 110101101 click H gives 110101111.
- 110101111 click F gives 110100110.
- 110100110 click B gives 100110110.
- 100110110 click G gives 100110010.
- 100110010 click C gives 101110010.
- 101110010 click D gives 101000010.

Terminal reward 0.

## H15

Start 011100011. Goal 010111101. Budget 4.

- 011100011 click B gives 001110011.
- 001110011 click H gives 001110001.
- 001110001 click B gives 011100001.
- 011100001 click I gives 011100000.

Terminal reward 0.

## H16

Start 011101001. Goal 111001010. Budget 5.

- 011101001 click E gives 011110001.
- 011110001 click C gives 010110001.
- 010110001 click A gives 110110001.
- 110110001 click H gives 110110011.
- 110110011 click D gives 110000011.

Terminal reward 0.

## H17

Start 000010110. Goal 111110110. Budget 6.

- 000010110 click B gives 010000110.
- 010000110 click A gives 110000110.
- 110000110 click F gives 110001111.
- 110001111 click D gives 110111111.
- 110111111 click H gives 110111101.
- 110111101 click B gives 100101101.

Terminal reward 0.

## H18

Start 001110001. Goal 110101000. Budget 8.

- 001110001 click E gives 001101001.
- 001101001 click G gives 001101101.
- 001101101 click I gives 001101100.
- 001101100 click G gives 001101000.
- 001101000 click F gives 001100001.
- 001100001 click B gives 011110001.
- 011110001 click A gives 111110001.
- 111110001 click C gives 110110001.

Terminal reward 0.

## H19

Start 010000000. Goal 100010101. Budget 8.

- 010000000 click G gives 010000100.
- 010000100 click F gives 010001101.
- 010001101 click I gives 010001100.
- 010001100 click B gives 000011100.
- 000011100 click C gives 001011100.
- 001011100 click A gives 101011100.
- 101011100 click F gives 101010101.
- 101010101 click C gives 100010101.

Terminal reward 1.

## H20

Start 101010010. Goal 001000001. Budget 4.

- 101010010 click H gives 101010000.
- 101010000 click G gives 101010100.
- 101010100 click C gives 100010100.
- 100010100 click G gives 100010000.

Terminal reward 0.
