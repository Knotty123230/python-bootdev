def get_num_words(input):
    if not input:
        return 0
    return len(input.split())

def count_words(input):
    input = input.lower()
    dict = {}

    arr = list(input)

    for ch in arr:
        if ch in dict:
            dict[ch] = dict[ch] + 1
        else:
            dict[ch] = 1
    return dict


def sort(input):
    res = dict(sorted(input.items(), reverse=True, key=lambda item: item[1]))
    return res


