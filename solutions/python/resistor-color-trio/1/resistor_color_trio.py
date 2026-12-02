def label(colors):
    color_list = []
    color_values = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    for index, color in enumerate(colors):
        color_list.append(color_values.index(color))
    color_str = str(color_list[0]) + str(color_list[1])
    color_result = (int(color_str) * (10 ** color_list[2]))

    if color_result == 99000000000:
        return "99 gigaohms"
    elif (1000000000000 > color_result > 999999999):
        return f"{int(color_result / 1000000000)} gigaohms"
    elif (1000000000 > color_result > 999999):
        return f"{int(color_result / 1000000)} megaohms"
    elif (1000000 > color_result > 999):
        return f"{int(color_result / 1000)} kiloohms"
    else:
        return f"{color_result} ohms"

    pass