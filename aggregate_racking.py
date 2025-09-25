# aggregate_racking.py
# September 25 2025
#
# Convert tabular racking data with one core section and location per row
# to a single row per location with all corresponding core sections.
# Reverses the output of separate_by_core.py.
#
# Input:
# CSV with no headers and data rows of form [Core ID, Location ID].
#
# Output:
# CSV with a single row for each unique Location ID followed by all
# Core IDs corresppnding to that location.

import csv

# Read UTF-8 encoded CSV file with two columns, section and location.
# Return list of (section, location) tuples.
def read_core_location_csv(cl_file: str) -> 'list[tuple[str, str]]':
    core_loc_data = []
    with open(cl_file, encoding='utf-8-sig') as f:
        reader = csv.reader(f)
        core_loc_data = [(core, loc) for core, loc in reader]
    return core_loc_data

def aggregate_core_locations(cl_data: 'list[tuple[str, str]]') -> 'dict[str, list]':
    agg = {}
    for core, loc in cl_data:
        if loc not in agg:
            agg[loc] = [core]
        else:
            agg[loc].append(core)
    return agg

def write_aggregate_csv(agg_file, agg_dict):
    with open(agg_file, 'wt', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        for loc, cores in agg_dict.items() :
            writer.writerow([loc] + cores)

if __name__ == "__main__":
    input_file = 'input.csv'
    cl_data = read_core_location_csv(input_file)
    agg_dict = aggregate_core_locations(cl_data)
    write_aggregate_csv(f"{input_file.split('.')[0]}_aggregated.csv", agg_dict)
    