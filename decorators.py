
"""

    Decorators that you may need to use to measure algorithm's parameters

"""

import time

def time_measure(func):
    """ Use this to measure function working time """
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter_ns()
        res = function(*args, **kwargs)
        print(time.perf_counter_ns() - start_time)
        return res
    return wrapper


