def calculate_wsjf(
    user_business_value,
    time_criticality,
    risk_reduction,
    job_size
):

    if job_size <= 0:
        raise ValueError("Job size must be greater than zero.")

    factors = [
        user_business_value,
        time_criticality,
        risk_reduction
    ]

    for factor in factors:
        if not 1 <= factor <= 10:
            raise ValueError("All factors must be between 1 and 10.")

    if not 1 <= job_size <= 10:
        raise ValueError("Job size must be between 1 and 10.")

    cost_of_delay = sum(factors)

    wsjf_score = cost_of_delay / job_size

    return round(wsjf_score, 2)