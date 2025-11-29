class Counter:
    def __init__(self, max_number):
        self.i = 0
        self.max_number = max_number

    def __iter__(self):
        self.i = 0
        return self

    def __next__(self):
        self.i += 1
        if self.i > self.max_number:
            raise StopIteration
        return self.i

count = Counter(5)
for elem in count:
    print(elem)


    def checker(*exc_types):
        def checker(function):
            def checker(*args, **kwargs):
                try:
                    result = function(*args, **kwargs)
                except (exc_types) as exc:
                    print(f"We have problems {exc}")
                else:
                    print(f"No problems. Result - {result}")

            return checker

        return checker


    @checker(NameError, TypeError, SyntaxError)
    def calculate(expression):
        return eval(expression)
