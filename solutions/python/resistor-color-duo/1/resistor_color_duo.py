def value(colors):
    color_list = []
    color_values = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    for index, color in enumerate(colors):
        color_list.append(color_values.index(color))
    color_str = str(color_list[0]) + str(color_list[1])
    return int(color_str)
    pass