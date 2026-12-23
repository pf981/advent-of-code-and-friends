// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: Fill/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// (writes "black" in every pixel). When no key is pressed, 
// the program clears the screen (writes "white" in every pixel).

(LOOP) // while True

// Address 24576 is 0 if key not pressed
// color=-1 (black) if key pressed else 0 (white)
@24576 // color = keypress
D=M
@color
M=D

@WHITE
D;JEQ
@color
M=-1
(WHITE)

// Screen is addresses 16384..24575
@16384 // i = 16384
D=A
@i
M=D

(PAINT)
    @color // D=color
    D=M
    @i // RAM[i]=color
    A=M
    M=D

    @i // i=i+1
    M=M+1

    @24575 // D = 24575-i
    D=A
    @i
    D=D-M

    @PAINT
    D;JGE

@LOOP
0;JMP
