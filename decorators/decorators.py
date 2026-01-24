import functools
import time

def do_twice(func):
    @functools.wraps(func)
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        return func(*args, **kwargs)
    return wrapper_do_twice


def timer(func):
   @functools.wraps(func)
   def wrapper(*args, **kwargs):
      start = time.perf_counter()
      value = func(*args, **kwargs)
      end = time.perf_counter()
      run_time = end - start
      print(f"Finished {func.__name__}() in {run_time:.4f} secs")
      return value
   return wrapper


