import collections
import enum
from typing import Self

MASK_32 = 0xFFFF_FFFF


def get_standard_op(n: int) -> tuple[int, int, int, int]:
    op = n >> 28
    a = n >> 6 & 7
    b = n >> 3 & 7
    c = n & 7
    return op, a, b, c


def get_special_op(n: int) -> tuple[int, int, int]:
    op = n >> 28
    a = n >> 25 & 7
    value = n & 0x1FFFFFF
    assert op == 13
    return op, a, value


class Status(enum.Enum):
    RUNNING = enum.auto()
    HALTED = enum.auto()


class Machine:
    @classmethod
    def from_path(cls, path: str) -> Self:
        nums = []
        with open(path, "rb") as f:
            while raw_bytes := f.read(4):
                if len(raw_bytes) != 4:
                    raise EOFError(f"Expected 4 bytes, got {len(raw_bytes)}")
                num = int.from_bytes(raw_bytes, byteorder="big", signed=False)
                nums.append(num)
        return cls(nums)

    def __init__(self, nums: list[int]):
        self.available = []
        self.platters = [nums]
        self.p = 0
        self.reg = [0] * 8
        self.state = Status.RUNNING
        self.input_q = collections.deque([])

    def input(self, s: str) -> None:
        self.input_q.extend(ord(c) for c in s)

    def run(self) -> None:
        while self.state != Status.HALTED:
            self.run_once()

    def run_once(self) -> None:
        if self.state == Status.HALTED:
            return

        op, a, b, c = get_standard_op(self.platters[0][self.p])

        match op:
            case 0:  # Conditional Move.
                # The register A receives the value in register B,
                # unless the register C contains 0.
                if self.reg[c] != 0:
                    self.reg[a] = self.reg[b]
            case 1:  # Array Index.
                # The register A receives the value stored at offset
                # in register C in the array identified by B.
                self.reg[a] = self.platters[self.reg[b]][self.reg[c]]
            case 2:  # Array Amendment.
                # The array identified by A is amended at the offset
                # in register B to store the value in register C.
                self.platters[self.reg[a]][self.reg[b]] = self.reg[c]
            case 3:  # Addition.
                # The register A receives the value in register B plus
                # the value in register C, modulo 2^32.
                self.reg[a] = (self.reg[b] + self.reg[c]) & MASK_32
            case 4:  # Multiplication.
                # The register A receives the value in register B times
                # the value in register C, modulo 2^32.
                self.reg[a] = (self.reg[b] * self.reg[c]) & MASK_32
            case 5:  # Division.
                # The register A receives the value in register B
                # divided by the value in register C, if any, where
                # each quantity is treated as an unsigned 32 bit number.
                self.reg[a] = (self.reg[b] // self.reg[c]) & MASK_32
            case 6:  # Not-And.
                # Each bit in the register A receives the 1 bit if
                # either register B or register C has a 0 bit in that
                # position.  Otherwise the bit in register A receives
                # the 0 bit.
                self.reg[a] = (~(self.reg[b] & self.reg[c])) & MASK_32

            # Other Operators.
            case 7:  # Halt.
                # The universal machine stops computation.
                self.state = Status.HALTED
            case 8:  # Allocation.
                # A new array is created with a capacity of platters
                # commensurate to the value in the register C. This
                # new array is initialized entirely with platters
                # holding the value 0. A bit pattern not consisting of
                # exclusively the 0 bit, and that identifies no other
                # active allocated array, is placed in the B register.
                if self.available:
                    i = self.available.pop()
                    self.platters[i] = [0] * self.reg[c]
                    self.reg[b] = i
                else:
                    self.platters.append([0] * self.reg[c])
                    self.reg[b] = len(self.platters) - 1

            case 9:  # Abandonment.
                # The array identified by the register C is abandoned.
                # Future allocations may then reuse that identifier.
                self.available.append(self.reg[c])
                self.platters[self.reg[c]].clear()

            case 10:  # Output.
                # The value in the register C is displayed on the console
                # immediately. Only values between and including 0 and 255
                # are allowed.
                print(chr(self.reg[c]), end="")

            case 11:  # Input.
                # The universal machine waits for input on the console.
                # When input arrives, the register C is loaded with the
                # input, which must be between and including 0 and 255.
                # If the end of input has been signaled, then the
                # register C is endowed with a uniform value pattern
                # where every place is pregnant with the 1 bit.
                if self.input_q:
                    self.reg[c] = self.input_q.popleft()
                else:
                    self.reg[c] = MASK_32

            case 12:  # Load Program.
                # The array identified by the B register is duplicated
                # and the duplicate shall replace the '0' array,
                # regardless of size. The execution finger is placed
                # to indicate the platter of this array that is
                # described by the offset given in C, where the value
                # 0 denotes the first platter, 1 the second, et
                # cetera.
                #
                # The '0' array shall be the most sublime choice for
                # loading, and shall be handled with the utmost
                # velocity.
                if self.reg[b]:
                    self.platters[0] = self.platters[self.reg[b]].copy()
                self.p = self.reg[c] - 1  # Increments later

            # Special Operators.
            case 13:  # Orthography.
                # The value indicated is loaded into the register A
                # forthwith.
                op, a, value = get_special_op(self.platters[0][self.p])
                self.reg[a] = value
            case _:
                raise ValueError(f"Unknown op: {op=}")

        self.p += 1


machine = Machine.from_path("data/sandmark.umz")
machine.run()
