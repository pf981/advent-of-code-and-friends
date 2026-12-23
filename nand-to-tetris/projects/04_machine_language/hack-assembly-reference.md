# Hack assembly reference

## Registers

| Name | What it is |
|---|---|
| `A` | 16-bit register: a value, or the address `M` and jumps use |
| `D` | 16-bit register: a value only |
| `M` | Not a register: shorthand for `RAM[A]` |
| `PC` | Address of the next instruction. You can't name it; jumps set it to `A`. |

**Clock:** one instruction runs per clock cycle. At the rising edge, `A`, `D`, `PC` and RAM (if `M` is written) all latch together.

## Instructions

| Type | Syntax | Effect | Binary |
|---|---|---|---|
| A-instruction | `@value` or `@symbol` | `A` = the number (0 to 32767) or the symbol's address | `0vvv vvvv vvvv vvvv` |
| C-instruction | `dest=comp;jump` | Compute, optionally store, optionally jump | `111a cccc ccdd djjj` |

## C-instruction parts

| Part | Required? | Every option | Meaning |
|---|---|---|---|
| dest | No | `M` `D` `MD` `A` `AM` `AD` `AMD` | Store the result in the named places. `M` is RAM[A]. |
| comp | Yes | `0` `1` `-1` `D` `A` `M` `!D` `!A` `!M` `-D` `-A` `-M` `D+1` `A+1` `M+1` `D-1` `A-1` `M-1` `D+A` `D+M` `D-A` `D-M` `A-D` `M-D` `D&A` `D&M` `D\|A` `D\|M` | What the ALU calculates. `!` is bitwise Not, `&` is And, `\|` is Or. |
| jump | No | `JGT` `JEQ` `JGE` `JLT` `JNE` `JLE` `JMP` | Jump to the address in A if the result is >0, =0, ≥0, <0, ≠0, ≤0, or always. Otherwise go to the next instruction. |

The 2nd edition writes `DM` and `ADM` instead of `MD` and `AMD`.

## Symbols

| Symbol | Value |
|---|---|
| `R0` to `R15` | 0 to 15 |
| `SP` `LCL` `ARG` `THIS` `THAT` | 0, 1, 2, 3, 4 |
| `SCREEN` | 16384 |
| `KBD` | 24576 |
| `(LABEL)` | Declares a label equal to the address of the next instruction. It takes up no memory. |
| Any other `@name` | A variable, allocated from RAM[16] upwards in order of first use |

## Memory map

| Addresses | Contents |
|---|---|
| 0 to 16383 | Data RAM |
| 16384 to 24575 | Screen: 256 rows × 32 words, each word is 16 pixels, 1 = black. Pixel (r, c) is bit `c%16` of `SCREEN + 32r + c/16`. |
| 24576 | Keyboard: the code of the key held, or 0 if none |

## Common patterns

| Goal | Code |
|---|---|
| D = 5 | `@5` `D=A` |
| D = x | `@x` `D=M` |
| x = D | `@x` `M=D` |
| x = x + 1 | `@x` `M=M+1` |
| D = *p | `@p` `A=M` `D=M` |
| goto LOOP | `@LOOP` `0;JMP` |
| if D > 0 goto LOOP | `@LOOP` `D;JGT` |
| Halt | `(END)` `@END` `0;JMP` |

## Rules

| Rule | Why |
|---|---|
| Constants only via `@` | `0`, `1` and `-1` are the only constants comp can produce |
| comp uses `A` or `M`, never both | The ALU's second input is one or the other |
| Don't use `M` in an instruction that jumps | `A` would be both the RAM address and the jump target |
| End with an infinite loop | Otherwise the PC runs on into empty memory |
| `//` starts a comment | |
