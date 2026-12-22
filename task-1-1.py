import builtins

def get_objects():
    result = []
    type_was = []
    bad_names = ['help', 'quit', 'exit', 'copyright', 'credits', 'license']

    for name in dir(builtins):
        if name in bad_names or name.startswith('_'):
            continue

        item = getattr(builtins, name)
        if isinstance(item, type):
            try:
                obj = item()
                type_name = type(obj).__name__

                if type_name not in type_was:
                    result.append(obj)
                    type_was.append(type_name)

            except:
                pass

    extra_types = [
        range(0), 
        enumerate([]),
        map(None, []),
        classmethod(lambda: None),
        staticmethod(lambda:None),
        None,
        NotImplemented,
        type('A', (), {}),
        ...,        
    ]

    for obj in extra_types:
        type_name = type(obj).__name__

        if type_name not in type_was:
            result.append(obj)
            type_was.append(type_name)

    result.sort(key = lambda x:type(x).__name__)
    
    return result

print(get_objects())
    
