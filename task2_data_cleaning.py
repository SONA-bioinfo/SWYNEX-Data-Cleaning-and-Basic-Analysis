
import csv
import os
import math

# ==========================================
# TASK 2: DATA CLEANING AND BASIC ANALYSIS
# Dataset: GSE326778
# ==========================================

input_path = (
    r"C:\Users\NewAdmin\Downloads"
    r"\GSE326778_normalized_data.txt"
    r"\GSE326778_normalized_data.txt"
)

output_folder = r"C:\Users\NewAdmin\Downloads"

probe_output = os.path.join(
    output_folder, "GSE326778_probe_summary.csv"
)

sample_output = os.path.join(
    output_folder, "GSE326778_sample_summary.csv"
)

report_output = os.path.join(
    output_folder, "GSE326778_task2_quality_report.txt"
)

# Counters and summary storage
total_probes = 0
duplicate_probes = 0
missing_values = 0
invalid_values = 0
valid_values = 0

seen_probes = set()
sample_names = []
sample_counts = []
sample_sums = []
sample_mins = []
sample_maxs = []

# ==========================================
# READ EXPRESSION MATRIX
# ==========================================

print("Reading expression matrix...")

with open(input_path, "r", encoding="utf-8",
          errors="replace", newline="") as source:

    reader = csv.reader(source, delimiter="\t")

    # Find the expression matrix header
    for row in reader:
        if row and row[0].strip().strip('"') == "ID_REF":
            header = row
            break
    else:
        raise ValueError("ID_REF header was not found.")

    sample_names = [
        name.strip().strip('"') for name in header[1:]
    ]

    number_of_samples = len(sample_names)

    sample_counts = [0] * number_of_samples
    sample_sums = [0.0] * number_of_samples
    sample_mins = [float("inf")] * number_of_samples
    sample_maxs = [float("-inf")] * number_of_samples

    # Prepare probe summary output
    with open(probe_output, "w", newline="",
              encoding="utf-8-sig") as probe_file:

        probe_writer = csv.writer(probe_file)

        probe_writer.writerow([
            "Probe_ID",
            "Valid_Values",
            "Missing_Values",
            "Mean_Expression",
            "Minimum_Expression",
            "Maximum_Expression"
        ])

        for row in reader:

            if not row:
                continue

            probe = row[0].strip().strip('"')

            if probe.startswith("!series_matrix_table_end"):
                break

            if not probe:
                continue

            values = row[1:]

            if len(values) != number_of_samples:
                invalid_values += 1
                continue

            total_probes += 1

            if probe in seen_probes:
                duplicate_probes += 1
            else:
                seen_probes.add(probe)

            probe_values = []
            probe_missing = 0

            for i, value in enumerate(values):

                value = value.strip().strip('"')

                if value in ("", "NA", "NaN", "nan", "null"):
                    probe_missing += 1
                    missing_values += 1
                    continue

                try:
                    number = float(value)

                    if not math.isfinite(number):
                        probe_missing += 1
                        missing_values += 1
                        continue

                except ValueError:
                    invalid_values += 1
                    continue

                valid_values += 1
                probe_values.append(number)

                sample_counts[i] += 1
                sample_sums[i] += number
                sample_mins[i] = min(sample_mins[i], number)
                sample_maxs[i] = max(sample_maxs[i], number)

            if probe_values:
                probe_mean = sum(probe_values) / len(probe_values)

                probe_writer.writerow([
                    probe,
                    len(probe_values),
                    probe_missing,
                    round(probe_mean, 5),
                    min(probe_values),
                    max(probe_values)
                ])
            else:
                probe_writer.writerow([
                    probe, 0, probe_missing, "", "", ""
                ])

# ==========================================
# SAMPLE-LEVEL SUMMARY
# ==========================================

with open(sample_output, "w", newline="",
          encoding="utf-8-sig") as sample_file:

    writer = csv.writer(sample_file)

    writer.writerow([
        "Sample_ID",
        "Valid_Probes",
        "Missing_Values",
        "Mean_Expression",
        "Minimum_Expression",
        "Maximum_Expression"
    ])

    for i, name in enumerate(sample_names):

        sample_missing = total_probes - sample_counts[i]

        if sample_counts[i] > 0:
            sample_mean = sample_sums[i] / sample_counts[i]

            writer.writerow([
                name,
                sample_counts[i],
                sample_missing,
                round(sample_mean, 5),
                sample_mins[i],
                sample_maxs[i]
            ])
        else:
            writer.writerow([
                name, 0, sample_missing, "", "", ""
            ])

# ==========================================
# QUALITY REPORT
# ==========================================

total_cells = total_probes * len(sample_names)

with open(report_output, "w", encoding="utf-8") as report:

    report.write("GSE326778 - TASK 2 QUALITY REPORT\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Total samples: {len(sample_names)}\n")
    report.write(f"Total probes processed: {total_probes}\n")
    report.write(f"Unique probe IDs: {len(seen_probes)}\n")
    report.write(f"Duplicate probe IDs: {duplicate_probes}\n")
    report.write(f"Total expression cells: {total_cells}\n")
    report.write(f"Valid numeric values: {valid_values}\n")
    report.write(f"Missing values: {missing_values}\n")
    report.write(f"Invalid values: {invalid_values}\n")

    if total_cells > 0:
        report.write(
            "Missing value percentage: "
            f"{missing_values / total_cells * 100:.4f}%\n"
        )

    report.write("\nOUTPUT FILES\n")
    report.write(probe_output + "\n")
    report.write(sample_output + "\n")
    report.write(report_output + "\n")

print("\nANALYSIS COMPLETED!")
print("Total samples:", len(sample_names))
print("Total probes processed:", total_probes)
print("Unique probe IDs:", len(seen_probes))
print("Duplicate probe IDs:", duplicate_probes)
print("Valid numeric values:", valid_values)
print("Missing values:", missing_values)
print("Invalid values:", invalid_values)
print("\nFiles saved:")
print(probe_output)
print(sample_output)
print(report_output)
