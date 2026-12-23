// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: Mult/Mult.asm

// Multiplies R0 and R1 and stores the result in R2.
// (R0, R1, R2 refer to RAM[0], RAM[1], and RAM[2], respectively.)

@2 // R2=0
M=0

@0 // i=R0
D=M
@i 
M=D

(LOOP) // while i != 0
    @i // D=i
    D=M
    @END
    D;JEQ

    // R2 += R1
    @1 // D=R1
    D=M
    @2 
    M=D+M

    @i // i -= 1
    M=M-1

    @LOOP
    0;JMP

(END)
