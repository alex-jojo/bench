# P09 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g2] D[g1] E[g1] F[g2] G[g3] H[g3] I[g1]

## H01

Start 111001100. Goal 011111000. Budget 6.

- 111001100 click I gives 111001101.
- 111001101 click E gives 111010101.
- 111010101 click G gives 111010001.
- 111010001 click E gives 111000001.
- 111000001 click B gives 101000001.
- 101000001 click I gives 101000000.

Terminal reward 0.

## H02

Start 011111101. Goal 011101100. Budget 6.

- 011111101 click D gives 011001001.
- 011001001 click I gives 011001000.
- 011001000 click D gives 011101000.
- 011101000 click B gives 001101000.
- 001101000 click G gives 001101100.
- 001101100 click B gives 011101100.

Terminal reward 1.

## H03

Start 000101100. Goal 111000001. Budget 5.

- 000101100 click F gives 001110100.
- 001110100 click D gives 001000000.
- 001000000 click I gives 001000001.
- 001000001 click A gives 101000001.
- 101000001 click B gives 111000001.

Terminal reward 1.

## H04

Start 000101001. Goal 001011011. Budget 4.

- 000101001 click C gives 011101001.
- 011101001 click B gives 001101001.
- 001101001 click H gives 001101011.
- 001101011 click E gives 001110001.

Terminal reward 0.

## H05

Start 100111000. Goal 001001000. Budget 7.

- 100111000 click C gives 111111000.
- 111111000 click G gives 111111100.
- 111111100 click D gives 111001000.
- 111001000 click D gives 111101000.
- 111101000 click B gives 101101000.
- 101101000 click A gives 001101000.
- 001101000 click D gives 001001000.

Terminal reward 1.

## H06

Start 100000111. Goal 000100101. Budget 4.

- 100000111 click A gives 000000111.
- 000000111 click D gives 000100011.
- 000100011 click H gives 000100001.
- 000100001 click G gives 000100101.

Terminal reward 1.

## H07

Start 011100001. Goal 011011100. Budget 5.

- 011100001 click E gives 011110001.
- 011110001 click A gives 111110001.
- 111110001 click D gives 111000001.
- 111000001 click D gives 111100001.
- 111100001 click F gives 111111001.

Terminal reward 0.

## H08

Start 101100110. Goal 010000111. Budget 5.

- 101100110 click D gives 101000010.
- 101000010 click I gives 101000011.
- 101000011 click G gives 101000111.
- 101000111 click A gives 001000111.
- 001000111 click C gives 010000111.

Terminal reward 1.

## H09

Start 001100011. Goal 011011101. Budget 7.

- 001100011 click B gives 011100011.
- 011100011 click E gives 011110001.
- 011110001 click E gives 011100001.
- 011100001 click G gives 011100101.
- 011100101 click D gives 011000001.
- 011000001 click F gives 011011001.
- 011011001 click D gives 011101001.

Terminal reward 0.

## H10

Start 010110000. Goal 000001101. Budget 7.

- 010110000 click E gives 010100000.
- 010100000 click F gives 011111000.
- 011111000 click D gives 011001000.
- 011001000 click I gives 011001001.
- 011001001 click D gives 011101001.
- 011101001 click B gives 001101001.
- 001101001 click F gives 001110001.

Terminal reward 0.

## H11

Start 001111101. Goal 011010000. Budget 4.

- 001111101 click H gives 001111111.
- 001111111 click I gives 001111110.
- 001111110 click H gives 001111100.
- 001111100 click D gives 001001000.

Terminal reward 0.

## H12

Start 000100000. Goal 111111001. Budget 7.

- 000100000 click E gives 000110000.
- 000110000 click F gives 001111000.
- 001111000 click A gives 101111000.
- 101111000 click G gives 101111100.
- 101111100 click B gives 111111100.
- 111111100 click G gives 111111000.
- 111111000 click I gives 111111001.

Terminal reward 1.

## H13

Start 011001010. Goal 111111100. Budget 8.

- 011001010 click H gives 011001000.
- 011001000 click E gives 011010000.
- 011010000 click B gives 001010000.
- 001010000 click C gives 010010000.
- 010010000 click G gives 010010100.
- 010010100 click H gives 010010110.
- 010010110 click D gives 010100010.
- 010100010 click E gives 010110000.

Terminal reward 0.

## H14

Start 001011100. Goal 111000111. Budget 5.

- 001011100 click D gives 001101000.
- 001101000 click H gives 001101010.
- 001101010 click I gives 001101011.
- 001101011 click F gives 001110011.
- 001110011 click B gives 011110011.

Terminal reward 0.

## H15

Start 100110010. Goal 010110100. Budget 6.

- 100110010 click G gives 100110110.
- 100110110 click C gives 111110110.
- 111110110 click B gives 101110110.
- 101110110 click H gives 101110100.
- 101110100 click A gives 001110100.
- 001110100 click C gives 010110100.

Terminal reward 1.

## H16

Start 110101110. Goal 011110001. Budget 8.

- 110101110 click A gives 010101110.
- 010101110 click E gives 010110100.
- 010110100 click I gives 010110101.
- 010110101 click E gives 010100101.
- 010100101 click C gives 011100101.
- 011100101 click G gives 011100001.
- 011100001 click H gives 011100011.
- 011100011 click E gives 011110001.

Terminal reward 1.

## H17

Start 000110001. Goal 111010101. Budget 8.

- 000110001 click D gives 000000001.
- 000000001 click F gives 001011001.
- 001011001 click D gives 001101001.
- 001101001 click E gives 001110001.
- 001110001 click F gives 001111001.
- 001111001 click E gives 001100001.
- 001100001 click C gives 010100001.
- 010100001 click G gives 010100101.

Terminal reward 0.

## H18

Start 110010011. Goal 011111101. Budget 8.

- 110010011 click H gives 110010001.
- 110010001 click C gives 111010001.
- 111010001 click D gives 111100001.
- 111100001 click A gives 011100001.
- 011100001 click H gives 011100011.
- 011100011 click G gives 011100111.
- 011100111 click F gives 011111111.
- 011111111 click H gives 011111101.

Terminal reward 1.

## H19

Start 101010100. Goal 111110110. Budget 6.

- 101010100 click D gives 101100000.
- 101100000 click B gives 111100000.
- 111100000 click E gives 111110000.
- 111110000 click B gives 101110000.
- 101110000 click D gives 101000000.
- 101000000 click C gives 110000000.

Terminal reward 0.

## H20

Start 000100001. Goal 001010011. Budget 4.

- 000100001 click D gives 000000001.
- 000000001 click F gives 001011001.
- 001011001 click H gives 001011011.
- 001011011 click F gives 001010011.

Terminal reward 1.
