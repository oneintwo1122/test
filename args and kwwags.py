def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    for value in kwargs.values():
        print(value, end=" ")
    print()
shipping_label("Mr","poopy","pants","III",street="fake street",road="11",house="12 diddyhouse")