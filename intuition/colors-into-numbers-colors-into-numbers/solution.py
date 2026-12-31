def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    ans = []
    n = len(all_colors)
    for ele in all_colors:
        if ele==color:
            ans.append(1)
        else:
            ans.append(0)
    return ans

