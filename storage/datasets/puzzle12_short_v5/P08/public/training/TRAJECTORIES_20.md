# P08 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g1] C[g2] D[g2] E[g1] F[g3] G[g2] H[g3] I[g1]

## H01

Start 100110110. Goal 111000010. Budget 7.

- 100110110 click G gives 100110010.
- 100110010 click E gives 100100010.
- 100100010 click C gives 101100010.
- 101100010 click D gives 101000010.
- 101000010 click E gives 101010010.
- 101010010 click B gives 111010010.
- 111010010 click E gives 111000010.

Terminal reward 1.

## H02

Start 011000100. Goal 100000010. Budget 8.

- 011000100 click C gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click G gives 010000001.
- 010000001 click D gives 010100001.
- 010100001 click I gives 010100000.
- 010100000 click H gives 010100010.
- 010100010 click A gives 100100010.
- 100100010 click D gives 100000010.

Terminal reward 1.

## H03

Start 100001110. Goal 001000010. Budget 7.

- 100001110 click F gives 100000110.
- 100000110 click G gives 100000010.
- 100000010 click A gives 000000010.
- 000000010 click I gives 000000011.
- 000000011 click C gives 001000011.
- 001000011 click D gives 001100011.
- 001100011 click I gives 001100010.

Terminal reward 0.

## H04

Start 111100011. Goal 001101001. Budget 6.

- 111100011 click C gives 110100011.
- 110100011 click H gives 110100000.
- 110100000 click I gives 110100001.
- 110100001 click A gives 000100001.
- 000100001 click G gives 000100101.
- 000100101 click D gives 000000101.

Terminal reward 0.

## H05

Start 000101101. Goal 110100110. Budget 5.

- 000101101 click C gives 001101101.
- 001101101 click I gives 001101100.
- 001101100 click G gives 001101000.
- 001101000 click I gives 001101001.
- 001101001 click C gives 000101001.

Terminal reward 0.

## H06

Start 110110001. Goal 101100110. Budget 5.

- 110110001 click G gives 110110101.
- 110110101 click I gives 110110100.
- 110110100 click E gives 110100110.
- 110100110 click A gives 000100110.
- 000100110 click G gives 000100010.

Terminal reward 0.

## H07

Start 100111111. Goal 000000111. Budget 6.

- 100111111 click E gives 100101111.
- 100101111 click B gives 110111111.
- 110111111 click E gives 110101111.
- 110101111 click D gives 110001111.
- 110001111 click F gives 110000111.
- 110000111 click A gives 000000111.

Terminal reward 1.

## H08

Start 110100011. Goal 001101000. Budget 6.

- 110100011 click C gives 111100011.
- 111100011 click F gives 111101011.
- 111101011 click E gives 111111011.
- 111111011 click H gives 111111000.
- 111111000 click G gives 111111100.
- 111111100 click A gives 001111100.

Terminal reward 0.

## H09

Start 000001001. Goal 101011100. Budget 6.

- 000001001 click B gives 010011001.
- 010011001 click A gives 100011001.
- 100011001 click H gives 100011010.
- 100011010 click H gives 100011000.
- 100011000 click G gives 100011100.
- 100011100 click C gives 101011100.

Terminal reward 1.

## H10

Start 101100101. Goal 111111011. Budget 4.

- 101100101 click E gives 101110111.
- 101110111 click B gives 111110111.
- 111110111 click F gives 111111111.
- 111111111 click G gives 111111011.

Terminal reward 1.

## H11

Start 101010100. Goal 001111110. Budget 5.

- 101010100 click I gives 101010101.
- 101010101 click A gives 001010101.
- 001010101 click F gives 001011101.
- 001011101 click D gives 001111101.
- 001111101 click H gives 001111110.

Terminal reward 1.

## H12

Start 110000111. Goal 011001110. Budget 8.

- 110000111 click C gives 111000111.
- 111000111 click B gives 101010111.
- 101010111 click H gives 101010100.
- 101010100 click G gives 101010000.
- 101010000 click H gives 101010010.
- 101010010 click E gives 101000010.
- 101000010 click C gives 100000010.
- 100000010 click H gives 100000000.

Terminal reward 0.

## H13

Start 000000111. Goal 101011010. Budget 8.

- 000000111 click C gives 001000111.
- 001000111 click E gives 001010111.
- 001010111 click I gives 001010110.
- 001010110 click G gives 001010010.
- 001010010 click B gives 011010010.
- 011010010 click E gives 011000010.
- 011000010 click G gives 011000110.
- 011000110 click C gives 010000110.

Terminal reward 0.

## H14

Start 001010111. Goal 101100010. Budget 7.

- 001010111 click E gives 001000111.
- 001000111 click G gives 001000011.
- 001000011 click C gives 000000011.
- 000000011 click F gives 000001011.
- 000001011 click I gives 000001010.
- 000001010 click B gives 010011010.
- 010011010 click A gives 100011010.

Terminal reward 0.

## H15

Start 110100110. Goal 111111111. Budget 4.

- 110100110 click C gives 111100110.
- 111100110 click E gives 111110110.
- 111110110 click I gives 111110111.
- 111110111 click F gives 111111111.

Terminal reward 1.

## H16

Start 100011110. Goal 001001111. Budget 5.

- 100011110 click H gives 100011100.
- 100011100 click A gives 000011100.
- 000011100 click C gives 001011100.
- 001011100 click I gives 001011101.
- 001011101 click E gives 001001111.

Terminal reward 1.

## H17

Start 001101100. Goal 101110010. Budget 4.

- 001101100 click D gives 001001100.
- 001001100 click A gives 101001100.
- 101001100 click D gives 101101100.
- 101101100 click B gives 111111100.

Terminal reward 0.

## H18

Start 011101000. Goal 101010000. Budget 7.

- 011101000 click D gives 011001000.
- 011001000 click F gives 011000000.
- 011000000 click E gives 011010010.
- 011010010 click I gives 011010011.
- 011010011 click H gives 011010000.
- 011010000 click B gives 001010000.
- 001010000 click A gives 101010000.

Terminal reward 1.

## H19

Start 011011101. Goal 000111110. Budget 4.

- 011011101 click F gives 011010101.
- 011010101 click A gives 101010101.
- 101010101 click C gives 100010101.
- 100010101 click A gives 000010101.

Terminal reward 0.

## H20

Start 001101001. Goal 100101111. Budget 8.

- 001101001 click I gives 001101000.
- 001101000 click H gives 001101010.
- 001101010 click I gives 001101011.
- 001101011 click G gives 001101111.
- 001101111 click A gives 101101111.
- 101101111 click E gives 101111111.
- 101111111 click C gives 100111111.
- 100111111 click E gives 100101111.

Terminal reward 1.
