import functools
import sys

sys.setrecursionlimit(15000)
b_input: list[str] = list()


def neededvars(func):

    b_input: list[str] = "[*5] [6] [0->9] [/3] [1->9] [bksp] [oct] [*6] [7]".split(" ")
    b_input: list[str] = [x[1:-1] for x in b_input]

    func.__globals__["b_input"] = b_input

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@neededvars
def snumber() -> int:
    unumbers: set[int] = set()

    def abutton(val: int, btn: str) -> int:
        if btn == "oct":
            return int(oct(val)[2:])
        elif btn == "bksp":
            return val // 10
        elif "->" in btn:
            a, b = btn.split("->")
            return int(str(val).replace(a, b))
        elif btn.startswith("*"):
            return val * int(btn[1:])
        elif btn.startswith("/"):
            return val // int(btn[1:])
        else:
            return int(btn) if val == 0 else int(str(val) + btn)

    def spress(cval: int, presses_left: int):
        unumbers.add(cval)

        if presses_left == 0:
            return

        for btn in b_input:
            next_val = abutton(cval, btn)
            spress(next_val, presses_left - 1)

    spress(0, 3)
    return sum(unumbers)


@neededvars
def sanumber() -> int:
    unumber: set[int] = set()

    def abutton(val: int, btn: str) -> int:
        if btn == "oct":
            next_val = int(oct(val)[2:])
        elif btn == "bksp":
            next_val = val // 10
        elif "->" in btn:
            a, b = btn.split("->")
            next_val = int(str(val).replace(a, b))
        elif btn.startswith("*"):
            next_val = val * int(btn[1:])
        elif btn.startswith("/"):
            next_val = val // int(btn[1:])
        else:
            next_val = int(btn) if val == 0 else int(str(val) + btn)

        return next_val if next_val <= 9999 else val

    def epstates(cval: int):
        if cval in unumber:
            return

        unumber.add(cval)

        for btn in b_input:
            next_val = abutton(cval, btn)
            epstates(next_val)

    epstates(0)
    return sum(unumber)


if __name__ == "__main__":
    print(f"Part 1 : {snumber()}")
    print(f"Part 2 : {sanumber()}")
