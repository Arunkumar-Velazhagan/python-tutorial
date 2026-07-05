#closure function
def outer(message):
    def inner():
        return f"Hello,{message}"
    return inner
arun=outer("Arunkumar")
print(arun())

#composed function
# The composed function when the output of the function becomes the input pf another-like f(g(x))
def add(x):
    return x+2
def multiple(x):
    return x*2
def composed(x):
    return add(multiple(x))
print(composed(2))


#partial function 
def partial(base_price,tax_rate):
    return base_price * (1+tax_rate)
print(partial(1000,0.18))
print(partial(500,0.18))



