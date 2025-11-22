import os
import shutil

# ====== 1) DEFINE DIRECTORIES ======
RESULTS_DIR = "notebooks/results"
VIS_DIR = os.path.join(RESULTS_DIR, "visualizations")

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(VIS_DIR, exist_ok=True)

print("Working dirs:")
print(" - Results:", RESULTS_DIR)
print(" - Visualizations:", VIS_DIR)
print()

# ====== 2) FILES WE WANT TO SAVE ======
RESULT_FILES = [
    "service_dims_metrics_recomputed.json",
    "sample_predictions_for_paper.csv",
    "reviews_with_weak_labels.csv",
    "weak_labels_counts.csv",
    "per_label_metrics_table.csv",
]

VIS_FILES = [
    "per_label_f1.png",
    "per_label_kappa.png",
    "label_counts_true.png",
    "cm_tangibles.png",
    "cm_reliability.png",
    "cm_responsiveness.png",
    "cm_assurance.png",
    "cm_empathy.png",
]

# ====== 3) MOVE RESULT FILES ======
def move_files(files, target_folder):
    moved = False
    for root, _, filenames in os.walk("."):
        for f in files:
            if f in filenames:
                src = os.path.join(root, f)
                dst = os.path.join(target_folder, f)
                shutil.copy2(src, dst)
                print(f"✔ Copied: {src} → {dst}")
                moved = True
    return moved

print("=== Moving result CSV/JSON files ===")
move_files(RESULT_FILES, RESULTS_DIR)

print("\n=== Moving visualization PNGs ===")
move_files(VIS_FILES, VIS_DIR)

print("\nDONE!")
print("All updated results & images are now saved inside:")
print(" → notebooks/results/")
print(" → notebooks/results/visualizations/")
