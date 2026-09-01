'''
A python module to exhibit the use of the __main__ name.
'''

def foo():
    ''' A test function. '''
    return 1

def main():
    # put all your main program driver code here
    print("This is the main function of the pi module.")
    return foo()

# main is called once when the script is executed.    
if __name__ == '__main__':
    main()



#%%
import matplotlib.pyplot as plt
import math as mt
import numpy as np


# Finding pi using different methods

def leibniz(n):
    """Calculate pi using the Leibniz formula."""
    pi_estimate = 0
    for k in range(n):
        pi_estimate += ((-1) ** k) / (2 * k + 1)
    return 4 * pi_estimate

def sharp(n):
    """Calculate pi using the Sharpe formula."""
    pi_estimate = 0
    for k in range(n):
        pi_estimate += (mt.factorial(4 * k) * (1103 + 26390 * k)) / (mt.factorial(k) ** 4 * 396 ** (4 * k))
    return (2 * mt.sqrt(2) / 9801) * pi_estimate

def monte_carlo(n):
    """Calculate pi using the Monte Carlo method."""
    inside_circle = 0
    for _ in range(n):
        x, y = np.random.rand(2)
        if x ** 2 + y ** 2 <= 1:
            inside_circle += 1
    return (inside_circle / n) * 4
# %%
