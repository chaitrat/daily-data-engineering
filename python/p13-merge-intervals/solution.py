"""Merge overlapping outage reports into separate periods of downtime."""


def merge_outages(outages):
    """Return the (start, end) periods covered by `outages`, earliest first.

    Outages that touch, where one ends as the next starts, become one period.
    """
    merged = []
    for start, end in sorted(outages):
        if merged and start <= merged[-1][1]:
            # max, not just `end`: this outage may sit inside the current period.
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [tuple(period) for period in merged]


if __name__ == "__main__":
    reports = [("11:00", "11:30"), ("09:00", "12:00"), ("14:00", "14:20"), ("09:30", "10:00")]
    for start, end in merge_outages(reports):
        print(start, "to", end)
