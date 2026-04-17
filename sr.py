import numpy as np
from pysr import PySRRegressor

def run(X, y, hof_directory_name=None):
    model = PySRRegressor(
        # Domination number usually uses these.
        unary_operators=["floor", "ceil"],
        binary_operators=["+", "-", "*", "/"],

        # Use L1 loss (absolute error).
        # For integer problems, if error < 1, it might effectively be 0.
        # Tbh I don't think this is true but whatever.
        elementwise_loss="L1DistLoss()",

        # Large search space (population) bc gradient stuff won't work well.
        # Sometimes the correct result is found early though.
        niterations=100,
        populations=100,

        # Allow slightly more complex equations to fit the floor/ceil structure.
        # Btw ground truth has complexity not larger than 11 but let's pretend
        # we don't know that.
        maxsize=25,

        # Reproducibility
        # FYI when I run this in Colab, the results are different.
        # Probably caused by different Julia/PySR version, or maybe
        # something to do with hardware idk.
        deterministic=True,
        random_state=67,
        parallelism='serial',

        output_directory=('result/' + hof_directory_name) if hof_directory_name else 'outputs',

        # Technically the equation we are looking for has loss == 0, since there is no noise and whatnot
        # And once PySR found an equation with loss == 0, the result won't change, so stopping early is OK
        # THIS IS VERY WRONG I TOTALLY FORGOT ABOUT COMPLEXITY WHEN I WRITE THIS PLEASE IGNORE
        # early_stop_condition=(
        #     "stop_if(loss, complexity) = loss == 0"
        # ),
    )

    model.fit(X, y, variable_names=['m', 'n'] if len(X[0]) == 2 else ['n'])

    best_eq = model.get_best().sympy_format
    return best_eq

import sympy
from fractions import Fraction

def get_first_float(equation):
    for atom in sympy.preorder_traversal(equation):
        if isinstance(atom, sympy.Float):
            return atom
    return False

def clean_constants(equation, max_denominator=10):
    """
    Walks through a SymPy equation and converts all Floats
    to their nearest simple Rational approximation.
    """
    clean_eq = equation
    float_in_eq = get_first_float(clean_eq)
    while float_in_eq:
        frac = Fraction(float(float_in_eq)).limit_denominator(max_denominator)
        new_float_val = sympy.Rational(frac.numerator, frac.denominator)
        clean_eq = clean_eq.subs(float_in_eq, new_float_val)
        print('Simplifying', float_in_eq, 'to', new_float_val, '. Current equation:', clean_eq)
        float_in_eq = get_first_float(clean_eq)

    # I originally used the commented code below.
    # You might ask why I use the code above instead. It is because sympy usually evaluate
    # somthing after substituting, causing new atom(s) to appear. So I changed the code to
    # use while loop. I leave the old code here not for historical reason.
    # for atom in sympy.preorder_traversal(equation):
    #   if isinstance(atom, sympy.Float):
    #     frac = Fraction(float(atom)).limit_denominator(max_denominator)
    #     new_float_val = sympy.Rational(frac.numerator, frac.denominator)
    #     clean_eq = clean_eq.subs(atom, new_float_val)
    #     print('Simplifying', atom, 'to', new_float_val, '. Current equation:', clean_eq)

    return clean_eq

def random_subset(X, y, n, seed=67):
    if seed is not None:
        np.random.seed(seed)

    if n > len(X):
        raise ValueError("dipikir mas")

    indices = np.random.choice(len(X), size=n, replace=False)
    return X[indices], y[indices]

def print_result(original, cleaned):
   print('=' * 67)
   print('Original result found by PySR:', original)
   print('Result with constants cleaned by sympy:', cleaned)
   print('=' * 67)