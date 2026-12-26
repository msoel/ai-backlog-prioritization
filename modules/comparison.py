def compare_priorities(rice_df, wsjf_df):

    if rice_df.empty or wsjf_df.empty:
        return None

    rice = rice_df[["id", "title", "rice_score"]].copy()

    wsjf = wsjf_df[["id", "wsjf_score"]].copy()

    rice["rice_rank"] = (
        rice["rice_score"]
        .rank(method="min", ascending=False)
        .astype(int)
    )

    wsjf["wsjf_rank"] = (
        wsjf["wsjf_score"]
        .rank(method="min", ascending=False)
        .astype(int)
    )

    comparison = rice.merge(
        wsjf,
        on="id",
        how="inner"
    )

    comparison["rank_difference"] = (
        comparison["rice_rank"]
        - comparison["wsjf_rank"]
    )

    return comparison.sort_values("rice_rank")