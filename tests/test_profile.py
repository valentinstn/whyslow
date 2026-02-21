from whyslow import profile


def test_decorator():
    @profile(open_flamechart=False)
    def add(a, b):
        return a + b

    result = add(1, 2)
    assert result == 3


def test_context_manager():
    with profile(open_flamechart=False):
        x = sum(range(100))
    assert x == 4950
