def cmp_to_key(comparator):
    class Kk:
        def __init__(self,obj):
            self.obj = obj

        def __lt__(self,other):
            result = comparator(self.obj,other.obj)
            return result == -1

        def __gt__(self, other):
            result = comparator(self.obj, other.obj)
            return result == 1

        def __eq__(self, other):
            result = comparator(self.obj, other.obj)
            return result == 0

    return lambda x: Kk(x)