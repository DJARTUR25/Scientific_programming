class score_filter:
    def __init__(self, min_score, max_score):
        self.min_score = min_score
        self.max_score = max_score

    def fit(self, x, y, iterable):
        self.x = x
        self.y = y
        self.iterable = iterable

    def __iter__(self):
        total_sum = sum(self.x) * sum(self.y)
        for i,j in self.iterable:
            sum_x = sum(self.x[:i+1])
            sum_y = sum(self.y[:j+1])

            intermediate_sum = sum_x * sum_y

            if (self.min_score < (intermediate_sum / total_sum) < self.max_score):
                yield (i, j)