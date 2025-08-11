class FlatIterator:
    def __init__(self, list_of_list):
        self.stack = [iter(list_of_list)]  
        self.current_iter = None

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            try:
                if self.current_iter is None:
                    element = next(self.stack[-1])
                else:
                    element = next(self.current_iter)
            except StopIteration:
                self.stack.pop()
                self.current_iter = None
                continue

            if isinstance(element, list):
                self.stack.append(iter(element))
                self.current_iter = None
            else:
                return element
        raise StopIteration



def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()