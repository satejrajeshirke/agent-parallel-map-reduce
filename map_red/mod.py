def map_reduce(items, map_fn, reduce_fn): return reduce_fn([map_fn(x) for x in items])
