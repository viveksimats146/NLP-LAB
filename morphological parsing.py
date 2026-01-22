def plural(noun):
    if noun.endswith('y'):
        return noun[:-1] + 'ies'
    else:
        return noun + 's'
print(plural("city"))
print(plural("book"))
