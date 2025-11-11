from multiprocessing import Pool

def dot_product(a, b):
    return sum(x * y for x, y in zip(a, b))

def parallel_dot_product(a, b):
    with Pool() as p:
        products = p.starmap(lambda x, y: x * y, zip(a, b))
    return sum(products)

