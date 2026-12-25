from modules.prioritization import calculate_rice

score = calculate_rice(
    reach=1000,
    impact=2,
    confidence=80,
    effort=5
)

print("RICE Score:", score)