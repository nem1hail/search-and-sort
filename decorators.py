
"""

    Decorators that you may need to use to measure algorithm's parameters

"""

import time
import tracemalloc

def time_measure(func):
    """ Use this to measure function working time """
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter_ns()
        res = func(*args, **kwargs)
        print(f'Working time: {time.perf_counter_ns() - start_time} nanoseconds')
        return res
    return wrapper


def memory_measure(func):
    """ Use this to measure function RAM consuming """
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        res = func(*args, **kwargs)
        peak = tracemalloc.get_traced_memory()[1]
        print(f'Memory used: {peak / 1024:.2f} KiB or KB or something, who knows')
        tracemalloc.stop()
        return res
    return wrapper


