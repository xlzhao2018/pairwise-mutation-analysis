# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 12:25:42 2025

@author: xzhao
"""

import os
from Bio import SeqIO
import csv

# Input/output paths
ref_folder = r"C:\Users\xzhao\Downloads\20250820040220414\reference_folder"
query_folder = r"C:\Users\xzhao\Downloads\20250820040220414\query_folder"
output_csv = r"C:\Users\xzhao\Downloads\20250820040220414\mutation_summary.csv"

# Mutations of interest
mutations_of_interest = ["D526A", "I527S", "S528A", "R529A", "Y547A", "T548A"]

# Load reference sequence (assume only one sequence in ref folder)
ref_file = [f for f in os.listdir(ref_folder) if f.endswith((".fasta", ".fa", ".faa"))][0]
ref_seq = str(next(SeqIO.parse(os.path.join(ref_folder, ref_file), "fasta")).seq)

# Function to compare sequences
def compare_sequences(ref_seq, query_seq):
    differences = []
    for i, (r, q) in enumerate(zip(ref_seq, query_seq), start=1):
        if r != q:
            differences.append(f"{r}{i}{q}")
    # Handle extra length if query longer
    if len(query_seq) > len(ref_seq):
        for i in range(len(ref_seq)+1, len(query_seq)+1):
            differences.append(f"-{i}{query_seq[i-1]}")
    return differences

# Collect results
results = []
mutation_to_files = {mut: [] for mut in mutations_of_interest}

for query_file in os.listdir(query_folder):
    if not query_file.endswith((".fasta", ".fa", ".faa")):
        continue
    
    query_seq = str(next(SeqIO.parse(os.path.join(query_folder, query_file), "fasta")).seq)
    diffs = compare_sequences(ref_seq, query_seq)

    # Calculate % difference
    percent_diff = (len(diffs) / len(ref_seq)) * 100 if len(ref_seq) > 0 else 0

    results.append([query_file, "; ".join(diffs), f"{percent_diff:.2f}%"])

    # Map mutations of interest to files
    for mut in mutations_of_interest:
        if mut in diffs:
            mutation_to_files[mut].append(f"{query_file} ({percent_diff:.2f}%)")

# Save results
with open(output_csv, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    
    writer.writerow(["Query File", "Differences", "% Difference"])
    writer.writerows(results)

    writer.writerow([])
    writer.writerow(["Mutation", "Files Containing Mutation (% Difference)"])
    for mut in mutations_of_interest:
        files = mutation_to_files.get(mut, [])
        writer.writerow([mut, "; ".join(files) if files else "None"])

print(f"Results saved to {output_csv}")
