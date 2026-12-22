class list_divider(list):
    
    def __truediv__ (self, k):
        if not isinstance(k, int):
            raise TypeError('Делить можно только на целое число!')
        if k <= 0:
            raise ValueError('Делитель должен быть больше нуля!')

        n = len(self)
        normal_size = n // k
        additional_size = n % k

        res = []
        start = 0

        for i in range(k):
            size = normal_size
            if i < additional_size:
                size += 1

            pie = self[start:start + size]
            res.append(pie)

            start = start + size

        return res
