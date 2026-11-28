import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    if lam > 0 and 0 <= k <= 50:
        pmf = (math.pow(lam, k) * math.exp(-lam)) / math.factorial(k)
        cdf = sum([(math.pow(lam, i) * math.exp(-lam)) / math.factorial(i) for i in range(k + 1)])

    output = {
        "pmf": pmf,
        "cdf": cdf
    }
    return output