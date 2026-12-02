def group_by_date(records):
    groups = {}
    for record in records:
        data = record["date"]
        if data not in groups:
            groups[data] = []
        groups[data].append(record)
    return groups


def daily_statistics(records):
    results = []
    groups = group_by_date(records)
    for date in sorted(groups):
        day = groups[date]
        temperatures = [r["temperature"] for r in day]
        mean = sum(temperatures) / len(temperatures)
        max_temp = max(temperatures)
        hottest = min(r["station"] for r in day if r["temperature"] == max_temp)
        above = sum(1 for t in temperatures if t > mean)
        results.append({
            "date": date,
            "mean_temperature": mean,
            "hottest_station": hottest,
            "above_mean": above,
            "temperature_range": max_temp - min(temperatures),
        })
    return results


def most_frequent_hottest(daily_stats):
    counts = {}
    for day in daily_stats:
        station = day["hottest_station"]
        counts[station] = counts.get(station, 0) + 1
    if not counts:
        return None
    best = max(counts.values())
    return min(s for s in counts if counts[s] == best)


if __name__ == "__main__":
    test_records = [
        {"date": "2026-01-01", "station": "S02", "temperature": 10.0},
        {"date": "2026-01-01", "station": "S01", "temperature": 10.0},
        {"date": "2026-01-01", "station": "S03", "temperature": 7.0},
        {"date": "2026-01-02", "station": "S01", "temperature": 5.0},
        {"date": "2026-01-02", "station": "S02", "temperature": 8.0},
        {"date": "2026-01-02", "station": "S03", "temperature": 6.0},
        {"date": "2026-01-03", "station": "S02", "temperature": 9.0},
        {"date": "2026-01-03", "station": "S01", "temperature": 1.0},
    ]
    stats = daily_statistics(test_records)
    assert len(stats) == 3
    assert stats[0]["hottest_station"] == "S01"
    assert stats[0]["above_mean"] == 2
    assert abs(stats[0]["mean_temperature"] - 9.0) < 1e-9
    assert stats[0]["temperature_range"] == 3.0
    assert stats[1]["hottest_station"] == "S02"
    assert stats[1]["above_mean"] == 1
    assert most_frequent_hottest(stats) == "S02"
    assert most_frequent_hottest([]) is None