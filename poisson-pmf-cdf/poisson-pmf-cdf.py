import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Calculates the Poisson PMF and CDF for a given rate (lam) and count (k).
    Returns a dictionary with 'pmf' and 'cdf'.
    """
    # Check that the average rate (lam) is positive and the count (k) is between 0 and 50
    if lam > 0 and 0 <= k <= 50:
        
        # Calculate the Probability Mass Function (PMF): P(X = k) = (lam^k * e^-lam) / k!
        # This gives the probability of getting *exactly* k events
        pmf = (math.pow(lam, k) * math.exp(-lam)) / math.factorial(k)
        
        # Calculate the Cumulative Distribution Function (CDF): P(X <= k)
        # Uses a list comprehension to compute the PMF for every integer i from 0 up to k,
        # and sums them all together to get the probability of getting *at most* k events
        cdf = sum([(math.pow(lam, i) * math.exp(-lam)) / math.factorial(i) for i in range(k + 1)])

    # Package the calculated results into a dictionary
    output = {
        "pmf": pmf,
        "cdf": cdf
    }
    return output