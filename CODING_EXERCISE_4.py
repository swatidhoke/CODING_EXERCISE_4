 TASKLIST = ['work,0650,0730',
            'read,1100,1115',
            'play,1210,1250',
            'read,1515,1530',
            'eat,1130,1430',
            'run,1750,1930',
            'eat,2000,2100',
            'play,1800,2100']


def parse_time(t):
    """Convert HHMM string to minutes from midnight."""
    hour = int(t[:2])
    minute = int(t[2:])
    return hour * 60 + minute

# 1. Print names of activities
activities = [entry.split(',')[0] for entry in TASKLIST]
print("1. Activities:", activities)

# 2. Print unique activities (preserving order)
seen = set()
unique_activities = []
for act in activities:
    if act not in seen:
        seen.add(act)
        unique_activities.append(act)
print("2. Unique activities:", unique_activities)

# 3. Print duration of each activity
durations = []
for entry in TASKLIST:
    _, start, end = entry.split(',')
    start_min = parse_time(start)
    end_min = parse_time(end)
    duration = end_min - start_min
    durations.append(duration)
print("3. Durations (minutes):", durations)

# 4. Check and print overlapping activities with overlap duration
print("4. Overlaps found:")
# Convert TASKLIST entries to tuples with parsed times
tasks = []
for entry in TASKLIST:
    act, start, end = entry.split(',')
    tasks.append((act, parse_time(start), parse_time(end)))

# Compare each pair for overlap
for i in range(len(tasks)):
    for j in range(i + 1, len(tasks)):
        act1, s1, e1 = tasks[i]
        act2, s2, e2 = tasks[j]

        # Check if time intervals overlap
        latest_start = max(s1, s2)
        earliest_end = min(e1, e2)
        overlap = earliest_end - latest_start

        if overlap > 0:
            # Format back to HHMM strings
            def to_hhmm(m):
                return f"{m // 60:02d}{m % 60:02d}"

            print(f"'{act1},{to_hhmm(s1)},{to_hhmm(e1)}' overlaps with '{act2},{to_hhmm(s2)},{to_hhmm(e2)}' for {overlap} minutes")
