# %%
import csv
import collections
import datetime
from ntpath import join
import os

# %%
## Set the working directory to the location of the logs.csv file
os.chdir("python_challenges/01_csv_log_analyzer")

# %%
INFO_DATA = []
INFO_DATA_COUNT = 0

DEBUG_DATA = []
DEBUG_DATA_COUNT = 0

ERROR_DATA = []
ERROR_DATA_COUNT = 0
ERROR_DATA_SERVCE_COUNTER = {}

WARNING_DATA = []
WARNING_DATA_COUNT = 0

most_logged_hours = {}
total = 0

with open("logs.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total += 1
        try:
            current_hour = row["timestamp"].split(" ")[1].split(":")[0]
            if current_hour in most_logged_hours:
                most_logged_hours[current_hour] += 1
            else:
                most_logged_hours[current_hour] = 1
        except Exception as e:
            continue
        match row["level"]:

            case "INFO":
                INFO_DATA.append(row)
                INFO_DATA_COUNT += 1

            case "DEBUG":
                DEBUG_DATA.append(row)
                DEBUG_DATA_COUNT += 1

            case "ERROR":
                ERROR_DATA.append(row)
                ERROR_DATA_COUNT += 1
                if row["service"] in ERROR_DATA_SERVCE_COUNTER:
                    ERROR_DATA_SERVCE_COUNTER[row["service"]] += 1
                else:
                    ERROR_DATA_SERVCE_COUNTER[row["service"]] = 1

            case "WARN":
                WARNING_DATA.append(row)
                WARNING_DATA_COUNT += 1


print(f"INFO: {INFO_DATA_COUNT}")
print(f"DEBUG: {DEBUG_DATA_COUNT}")
print(f"ERROR: {ERROR_DATA_COUNT}")
print(f"WARN: {WARNING_DATA_COUNT}")
print(f"Total: {total}")


most_error_services = [
    k
    for k, v in ERROR_DATA_SERVCE_COUNTER.items()
    if v == max(ERROR_DATA_SERVCE_COUNTER.values())
]

most_error_messages_by_count = {}
for e in ERROR_DATA:
    if e["message"] in most_error_messages_by_count:
        most_error_messages_by_count[e["message"]] += 1
    else:
        most_error_messages_by_count[e["message"]] = 1

sorted_most_error_messages_by_count = sorted(
    most_error_messages_by_count.items(), key=lambda item: item[1], reverse=True
)
sorted_most_error_messages_by_count[:5]


date_now = datetime.datetime.now()
print(f"Report generated at: {date_now}")


print(
    f"Service with most errors: {', '.join([k for k, v in ERROR_DATA_SERVCE_COUNTER.items() if v == max(ERROR_DATA_SERVCE_COUNTER.values())])}. Number of errors: {max(ERROR_DATA_SERVCE_COUNTER.values())}"
)

highest_most_logged_hours = 0
for v in most_logged_hours.values():
    if v > highest_most_logged_hours:
        highest_most_logged_hours = v

print(
    f"Hours with most logs: {', '.join([k for k, v in most_logged_hours.items() if v == highest_most_logged_hours])}. Number of logs: {highest_most_logged_hours}"
)

# %%
with open("report.txt", "w") as f:
    f.write("=== Log Analysis Report ===\n")
    f.write(f"Generated: {str(date_now).split('.')[0]}\n")
    f.write(
        f"Total entries: {INFO_DATA_COUNT + DEBUG_DATA_COUNT + ERROR_DATA_COUNT + WARNING_DATA_COUNT}\n"
    )
    f.write(
        f"Malformed rows skipped: {total - (INFO_DATA_COUNT + DEBUG_DATA_COUNT + ERROR_DATA_COUNT + WARNING_DATA_COUNT)}\n\n"
    )
    f.write("--- Counts by Level ---\n")
    f.write(f"INFO    : {INFO_DATA_COUNT}\n")
    f.write(f"WARN    : {WARNING_DATA_COUNT}\n")
    f.write(f"ERROR   : {ERROR_DATA_COUNT}\n")
    f.write(f"DEBUG   : {DEBUG_DATA_COUNT}\n\n")
    f.write("--- Busiest Hour ---\n")
    f.write(
        f"Hour {', '.join([k for k, v in most_logged_hours.items() if v == highest_most_logged_hours])} had {highest_most_logged_hours} entries\n\n"
    )
    f.write("--- Top Error-Producing Service ---\n")
    f.write(
        f"{most_error_services[0]}: {ERROR_DATA_SERVCE_COUNTER[most_error_services[0]]} errors\n\n"
    )
    f.write("--- Top 5 Error Messages ---\n")
    for i, (message, count) in enumerate(sorted_most_error_messages_by_count[:5]):
        f.write(f"{i+1}. ({count}x) {message}\n")


# %%
