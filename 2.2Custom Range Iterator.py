class CustomRange:
    def __init__(self, *args):
        if len(args) == 1:
            self.start = 0
            self.end = args[0]
            self.steps = 1
        elif len(args) == 2:
            self.start, self.end = args
            self.steps = 1
        else:
            self.start, self.end, self.steps = args



    def __iter__(self):
        return self

    def __next__(self):

        if self.steps > 0:
            if self.start >= self.end:
                raise StopIteration
            current = self.start
            self.start += self.steps
            return current
        else:
            if self.end >= self.start:
                raise StopIteration
            current = self.start
            self.start += self.steps
            return current

    def reset(self):
        self.start = self.start


class EvenNumbers:
    def __init__(self, *args):
        if len(args) == 1:
            self.start = 0
            self.end = args[0]
        else:
            self.start, self.end = args

    def __iter__(self):
        return self

    def __next__(self):
        if self.start >= self.end:
            raise StopIteration
        current = self.start+1
        self.start += 2
        return current



print("Custom Range 0 to 10:")
for num in CustomRange(0, 2, 0.5):
    print(num, end=" ")

print("\n\nEven Numbers 1 to 20:")
for num in EvenNumbers(1, 20):
    print(num, end=" ")

print("\n\nTest Reset:")
my_range = CustomRange(3)
for num in my_range:
    print(num, end=" ")
print()
my_range.reset()
for num in my_range:
    print(num, end=" ")