import functools

path_length: int
input: str
path: str
diffdict: dict[tuple[str, str], int]


def neededvars(func):
    input = "vvbbyobvroovbrvbyvrbbovobrybvbrvoyorrvbrvroybyoyyvyvrooyoyrobrrrboyvorybybyvbobyoyyvboybbrrobvboyorrovyyobrybovbovrvbvbvvbboyrbvyrbvvoybybvbrobyvvrvovooyyboovybbvyrbovrvyvvbvvvvbrboborvrbbvvbybovoryoboobyvvyvbvryyoooorbovbovorbrbrybrovbrbbyvrbbvbbyvboororrbobbyororryrovbobbovobyroybryvvybbbrybvobyvoyyrrbrvbroovryoybroybvybbbbryvoborbvbboovboovrrvvbbyorbboyvroorobyobyovyrboboyvbvyrvroyyvyvvovrvvvbbvbbbbvbobvvrbroyooryobvoyvyovroyybvyyyoovvborbobyrorrbrryvyyyvovvvyvbbyrrvoybobyrobobbobvyovvryvvbbobrrbrbyybooorbboybbrryvvrbbbovyyvvbboobbrvrvobvyvvvrvbrrvvyobyvvrbboyoobobyvyybvoyoobrbvbrrvrbrvbyyyyvrrbyovovvbobyoobvoyrryrryorvrvvbboboyyvobrvybvovovbryyyoobrvrybbryrrbrorvvrvoorbboyooyrvboyooooyoyrorboybbbbbbyvvrrrovbyybvryoryovvvrbbbbrbrryooryryobvbvvvybbbbrrrrbbooobrbyobybbboyoryrvobryboyvbryorrbryoyrrvoyyvbvoyvbvyoyvrbooorvbryoooorvrobobbbrybyvyovvoyyyvoboybyorrooyyvvvobyoybovvborrvyvvbbyvybryooobyvyobbyrbv"
    path = "roygbv"
    path_length = len(path)

    diffdict = dict()

    for i in range(1, path_length + 1):
        for j in range(1, path_length + 1):
            if i < j:
                diffdict[(path[i - 1], path[j - 1])] = j - i

            else:
                diffdict[(path[i - 1], path[j - 1])] = path_length - i + j

    func.__globals__["input"] = input
    func.__globals__["path"] = path
    func.__globals__["path_length"] = path_length
    func.__globals__["diffdict"] = diffdict

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@neededvars
def day02p1() -> int:

    steps = 0
    current = path[0]

    for i in input:
        steps += diffdict[(current, i)]
        current = i

    return steps


@neededvars
def day02p2() -> int:

    input_frequency = dict()
    total_input = 0

    for i in input:
        if i in input_frequency:
            input_frequency[i] += 1
        else:
            input_frequency[i] = 1

        total_input += 1

    steps = 0
    current = 0

    while total_input > 0:
        if input_frequency[path[current]] > 0:
            steps += (
                input_frequency[path[current]]
                * diffdict[(path[current], path[current])]
            )
            total_input -= input_frequency[path[current]]
            input_frequency[path[current]] = 0

        else:
            a = 1
            while True:
                try:
                    if input_frequency[path[current - a]] > 0:
                        steps += diffdict[(path[current], path[current - a])]
                        input_frequency[path[current - a]] -= 1
                        total_input -= 1
                        current = current - a
                        break
                    else:
                        a += 1
                except:
                    a += 1
                    continue
    return steps


if __name__ == "__main__":
    print(f"Steps given follow input: {day02p1()}")
    print(f"Maximum Plausible Steps given input: {day02p2()}")
