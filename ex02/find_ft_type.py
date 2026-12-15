def all_thing_is_obj(object: any) -> int:
    if type(object) is list:
        print("List")
    elif type(object) is tuple:
        print("Tuple")
    elif type(object) is set:
        print("Set")
    elif type(object) is dict:
        print("Dictionary")
    return 42
