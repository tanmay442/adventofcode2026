import functools

seed: str
password_start: int
password_length: int


def neededvars(func):

    parameters: str = """Seed: cwnfmhvt
Password start: 1347
Password length: 16
"""

    values = dict(line.split(": ") for line in parameters.strip().splitlines())

    func.__globals__["seed"] = values["Seed"]
    func.__globals__["password_start"] = int(values["Password start"])
    func.__globals__["password_length"] = int(values["Password length"])

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@neededvars
def word_pass() -> str:
    text = seed
    step = 1
    last_index = password_start + password_length - 1

    while len(text) < last_index:
        text += text[step - 1 : step - 1 + step][::-1]
        step += 1

    return text[password_start - 1 : last_index]


@neededvars
def word_pass_extended() -> str:
    start = password_start + 100000000000000
    last_index = start + password_length - 1

    def length(steps: int) -> int:
        return len(seed) + steps * (steps + 1) // 2

    low, high = 0, 1
    while length(high) < last_index:
        high *= 2
    while low < high:
        steps = (low + high) // 2
        if length(steps) >= last_index:
            high = steps
        else:
            low = steps + 1
    total_steps = low

    def letter(index: int, step: int) -> str:
        while step > 0:
            before = length(step - 1)
            if index >= before:
                index = 2 * step - 2 - (index - before)
                step -= 1
            else:
                low, high = 0, step - 1
                while low < high:
                    mid = (low + high) // 2
                    if length(mid) > index:
                        high = mid
                    else:
                        low = mid + 1
                step = low
        return seed[index]

    return "".join(
        letter(start - 1 + offset, total_steps) for offset in range(password_length)
    )


if __name__ == "__main__":
    print(f"Password: {word_pass()}")
    print(f"Password (extended start): {word_pass_extended()}")
