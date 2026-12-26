from modules.wsjf import calculate_wsjf

score = calculate_wsjf(
    user_business_value=8,
    time_criticality=9,
    risk_reduction=7,
    job_size=4
)

print("WSJF Score:", score)