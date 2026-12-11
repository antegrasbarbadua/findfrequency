def FindFrequency(text):
    import string
    from string import punctuation
    dict = {}
    punct = string.punctuation
    dictpunct = "[()]"
    text = text.lower().translate(str.maketrans("", "", string.punctuation)) #why not just have it be like replace except for every character???
    list = text.split()
    for element in list:
        dict[element] = 0
    for element in list:
        dict[element] = dict[element]+1
    return(str(sorted(dict.items(), key=lambda item: item[1], reverse=True))).translate(str.maketrans("", "", dictpunct)) #dont ask me what this does i copied it from stackoverflow