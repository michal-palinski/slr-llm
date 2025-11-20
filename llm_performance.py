import pandas as pd
import json
from pathlib import Path

# Directories containing JSON files
claude_dir = Path("./out/rte/claude")
openai_dir = Path("./out/rte/openai")
grok_dir = Path("./out/rte/grok")
gemini_dir = Path("./out/rte/gemini")

# List to collect all data
all_data = []

# Read Claude JSON files
print("Reading Claude outputs...")
for json_file in sorted(claude_dir.glob("*.json")):
    # Parse filename to get pub_id and model
    filename = json_file.stem  # e.g., "1_haiku", "14_sonnet", "14_haiku_temp0"
    
    # Handle different filename patterns
    # Pattern 1: {pub_id}_{model}_temp0 (e.g., "14_haiku_temp0")
    # Pattern 2: {pub_id}_{model} (e.g., "14_haiku")
    
    if "_temp0" in filename:
        # Remove _temp0 suffix to parse
        base_filename = filename.replace("_temp0", "")
        parts = base_filename.rsplit("_", 1)
        if len(parts) == 2:
            pub_id = parts[0]
            model = parts[1] + "_temp0"  # Add back the temp0 to model name
        else:
            continue
    else:
        # Regular filename without temp0
        parts = filename.rsplit("_", 1)
        if len(parts) == 2:
            pub_id = parts[0]
            model = parts[1]
        else:
            continue
    
    # Read JSON file
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Extract estimates
        estimates = data.get('estimates', [])
        
        # Add metadata to each estimate
        for estimate in estimates:
            estimate['pub_id'] = pub_id
            estimate['model'] = model
            estimate['source_json'] = json_file.name
            all_data.append(estimate)
        
        print(f"✓ {json_file.name}: {len(estimates)} estimates")
    
    except Exception as e:
        print(f"✗ Error reading {json_file.name}: {e}")

# Read OpenAI JSON files
print("\nReading OpenAI outputs...")
if openai_dir.exists():
    for json_file in sorted(openai_dir.glob("*.json")):
        # Parse filename to get pub_id and model
        filename = json_file.stem  # e.g., "1_gpt5" or "14_gpt5-mini"
        parts = filename.rsplit("_", 1)  # Split from the right
        
        if len(parts) == 2:
            pub_id = parts[0]
            model = parts[1]  # e.g., "gpt5" or "gpt5-mini"
        else:
            continue
        
        # Read JSON file
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Extract estimates
            estimates = data.get('estimates', [])
            
            # Add metadata to each estimate
            for estimate in estimates:
                estimate['pub_id'] = pub_id
                estimate['model'] = model
                estimate['source_json'] = json_file.name
                all_data.append(estimate)
            
            print(f"✓ {json_file.name}: {len(estimates)} estimates")
        
        except Exception as e:
            print(f"✗ Error reading {json_file.name}: {e}")
else:
    print(f"⚠ OpenAI directory not found: {openai_dir}")

# Read Grok JSON files
print("\nReading Grok outputs...")
if grok_dir.exists():
    for json_file in sorted(grok_dir.glob("*.json")):
        # Parse filename to get pub_id and model
        filename = json_file.stem  # e.g., "1_grok", "14_grok"
        parts = filename.rsplit("_", 1)  # Split from the right
        
        if len(parts) == 2:
            pub_id = parts[0]
            model = parts[1]  # e.g., "grok"
        else:
            continue
        
        # Read JSON file
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Extract estimates
            estimates = data.get('estimates', [])
            
            # Add metadata to each estimate
            for estimate in estimates:
                estimate['pub_id'] = pub_id
                estimate['model'] = model
                estimate['source_json'] = json_file.name
                all_data.append(estimate)
            
            print(f"✓ {json_file.name}: {len(estimates)} estimates")
        
        except Exception as e:
            print(f"✗ Error reading {json_file.name}: {e}")
else:
    print(f"⚠ Grok directory not found: {grok_dir}")

# Read Gemini JSON files
print("\nReading Gemini outputs...")
if gemini_dir.exists():
    for json_file in sorted(gemini_dir.glob("*.json")):
        # Parse filename to get pub_id and model
        filename = json_file.stem  # e.g., "1_gemini-2-5-flash", "14_gemini-2-5-flash"
        parts = filename.rsplit("_", 1)  # Split from the right
        
        if len(parts) == 2:
            pub_id = parts[0]
            model = parts[1]  # e.g., "gemini-2-5-flash"
        else:
            continue
        
        # Read JSON file
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Extract estimates
            estimates = data.get('estimates', [])
            
            # Add metadata to each estimate
            for estimate in estimates:
                estimate['pub_id'] = pub_id
                estimate['model'] = model
                estimate['source_json'] = json_file.name
                all_data.append(estimate)
            
            print(f"✓ {json_file.name}: {len(estimates)} estimates")
        
        except Exception as e:
            print(f"✗ Error reading {json_file.name}: {e}")
else:
    print(f"⚠ Gemini directory not found: {gemini_dir}")



# Create DataFrame
df = pd.DataFrame(all_data)

print(f"\n{'='*80}")
print(f"Total records: {len(df)}")
print(f"Unique pub_ids: {df['pub_id'].nunique()}")
print(f"Models: {sorted(df['model'].unique())}")
print(f"\nRecords per model:")
print(df['model'].value_counts().sort_index())
print(f"{'='*80}")

# Fix estimation_method column - convert lists to strings
if 'estimation_method' in df.columns:
    def normalize_estimation_method(val):
        if isinstance(val, list):
            # If it's a list, join with comma or take first element
            return val[0] if len(val) > 0 else None
        return val
    
    df['estimation_method'] = df['estimation_method'].apply(normalize_estimation_method)
    print("✓ Normalized estimation_method column to strings")
    
    # Show unique values
    print(f"\nUnique estimation methods: {df['estimation_method'].unique()}")
    print(f"\nEstimation method counts:")
    print(df['estimation_method'].value_counts())

 # Create a mapping for common country codes
country_mapping = {
        'Russia': 'RUS',
        'Poland': 'POL',
        'Hungary': 'HUN',
        'Czech Republic': 'CZE',
        'Czechia': 'CZE',
        'Slovakia': 'SVK',
        'Slovak Republic': 'SVK',
        'Ukraine': 'UKR',
        'Bulgaria': 'BUL',
        'Croatia': 'CRO',
        'Estonia': 'EST',
        'Latvia': 'LAT',
        'Lithuania': 'LIT',
        'Romania': 'ROM',
        'Slovenia': 'SLO',
        'Serbia': 'SRB',
        'Kazakhstan': 'KAZ',
        'Albania': 'ALB',
        'Bosnia': 'BIH',
        # Add more mappings as needed
    }
df['country_normalized'] = df['country'].map(country_mapping).fillna(df['country'])

# Load ground truth data
import numpy as np
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

gt_path = Path("./in/rte/survey2.dta")
gt_df = pd.read_stata(gt_path)

print(f"Ground truth data loaded: {len(gt_df)} records")

# Standardize coefficient function (same as in eval_llm.py)
def _parse_to_float(x):
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        # Handle comma as decimal separator
        x = x.replace(',', '.')
        try:
            return float(x)
        except ValueError:
            return None
    return None

def round_half_up_3(x):
    if x is None or pd.isna(x):
        return None
    try:
        return float(Decimal(str(x)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
    except (InvalidOperation, ValueError):
        return None

def standardize_coefficient(x):
    """Standardize coefficient to 3 decimals, removing trailing zeros."""
    x_float = _parse_to_float(x)
    if x_float is None:
        return None
    rounded = round_half_up_3(x_float)
    if rounded is None:
        return None
    # Convert to string with up to 3 decimals, removing trailing zeros
    formatted = f'{rounded:.3f}'.rstrip('0').rstrip('.')
    return formatted

print("✓ Coefficient standardization functions defined")

# Prepare ground truth data
gt_prepared = gt_df.copy()

# Rename 'return' to 'coefficient' if needed
if 'return' in gt_prepared.columns:
    gt_prepared = gt_prepared.rename(columns={'return': 'coefficient'})

# Standardize coefficient
gt_prepared['coef_match'] = gt_prepared['coefficient'].apply(standardize_coefficient)

# Convert pub_id to string for matching
gt_prepared['pub_id'] = gt_prepared['pub_id'].astype(str)

# in gt country column already contains iso3
gt_prepared['country_normalized'] = gt_prepared['country']

print(f"✓ Ground truth prepared: {len(gt_prepared)} records")
print(f"  Unique countries: {gt_prepared['country'].nunique()}")
print(f"  Unique pub_ids: {gt_prepared['pub_id'].nunique()}")
print(f"\nSample GT data:")
gt_prepared[['pub_id', 'country_normalized', 'coefficient', 'coef_match']].head(10)

# Prepare LLM data (Claude extractions)
df_prepared = df.copy()

# Standardize country names to match GT
df_prepared['country_normalized'] = df_prepared['country'].map(country_mapping).fillna(df_prepared['country'])

# Standardize coefficient
df_prepared['coef_match'] = df_prepared['coefficient'].apply(standardize_coefficient)

print(f"✓ LLM data prepared: {len(df_prepared)} records")
print(f"  Unique countries: {df_prepared['country_normalized'].nunique()}")
print(f"  Unique pub_ids: {df_prepared['pub_id'].nunique()}")
print(f"\nSample LLM data:")
print(df_prepared[['pub_id', 'model', 'country_normalized', 'coefficient', 'coef_match']].head(10))

# ============================================================================
# CALCULATE PER-PAPER RECALL AND STATISTICS
# ============================================================================
print(f"\n{'='*80}")
print("CALCULATING PER-PAPER RECALL STATISTICS")
print(f"{'='*80}\n")

# Matching columns
matching_cols = ['pub_id', 'country_normalized', 'coef_match']

# Get papers that are in in/rte directory
input_dir = Path("in/rte")
available_pdfs = set([f.stem for f in input_dir.glob("*.pdf")])
print(f"PDFs in in/rte: {len(available_pdfs)}")

# Filter GT to only papers in in/rte
gt_papers_with_data = gt_prepared[gt_prepared[matching_cols].notna().all(axis=1)]['pub_id'].unique()
gt_papers_filtered = [p for p in gt_papers_with_data if str(p) in available_pdfs]
print(f"Papers with GT data: {len(gt_papers_filtered)}\n")

# Model name mapping for display
model_name_mapping = {
    'grok': 'grok-4-fast-reasoning',
    'gpt5': 'gpt-5',
    'gpt5-mini': 'gpt-5-mini',
    'sonnet': 'sonnet-4.5',
    'haiku': 'haiku-4.5',
    'gemini-2-5-flash': 'gemini-2.5-flash'
}

# Collect statistics for each model
model_statistics = []

for model in sorted(df_prepared['model'].unique()):
    # Exclude temp models (temp0, temp05)
    if 'temp0' in model.lower() or 'temp05' in model.lower():
        continue
    
    display_name = model_name_mapping.get(model, model)
    per_paper_recalls = []
    
    print(f"Processing {display_name}...")
    
    for pub_id in sorted(gt_papers_filtered):
        # Filter GT for this paper
        gt_paper = gt_prepared[gt_prepared['pub_id'] == pub_id].copy()
        gt_paper = gt_paper[gt_paper[matching_cols].notna().all(axis=1)]
        total_gt = len(gt_paper[matching_cols].drop_duplicates())
        
        if total_gt == 0:
            continue
        
        # Filter LLM data for this paper and model
        llm_paper = df_prepared[
            (df_prepared['pub_id'] == pub_id) & 
            (df_prepared['model'] == model)
        ].copy()
        llm_paper = llm_paper[llm_paper[matching_cols].notna().all(axis=1)]
        
        # Match with ground truth
        if len(llm_paper) > 0:
            matched = pd.merge(
                gt_paper[matching_cols].drop_duplicates(),
                llm_paper[matching_cols].drop_duplicates(),
                on=matching_cols,
                how='inner'
            )
            matched_count = len(matched)
        else:
            matched_count = 0
        
        # Calculate recall for this paper
        recall = matched_count / total_gt if total_gt > 0 else 0
        per_paper_recalls.append(recall)
    
    if per_paper_recalls:
        # Calculate statistics
        mean_recall = np.mean(per_paper_recalls)
        std_recall = np.std(per_paper_recalls)
        median_recall = np.median(per_paper_recalls)
        count_100 = sum(1 for r in per_paper_recalls if r == 1.0)
        count_0 = sum(1 for r in per_paper_recalls if r == 0.0)
        n_papers = len(per_paper_recalls)
        
        model_statistics.append({
            'Model': display_name,
            'N_Papers': n_papers,
            'Mean_Recall': mean_recall,
            'Mean_Recall_%': mean_recall * 100,
            'Std_Dev': std_recall,
            'Std_Dev_%': std_recall * 100,
            'Median_Recall': median_recall,
            'Median_%': median_recall * 100,
            'Count_100%': count_100,
            'Count_0%': count_0
        })
        
        print(f"  {display_name:30s}: mean={mean_recall:.3f} ({mean_recall*100:.1f}%), std={std_recall:.3f}, 100%={count_100}, 0%={count_0}")

# Create DataFrame
stats_df = pd.DataFrame(model_statistics)

# Sort by mean recall descending
stats_df = stats_df.sort_values('Mean_Recall', ascending=False)

# Display table
print(f"\n{'='*80}")
print("MODEL PERFORMANCE STATISTICS (Country + Coefficient)")
print(f"{'='*80}\n")
print(stats_df.to_string(index=False))

# ============================================================================
# EXPORT TO EXCEL
# ============================================================================
print(f"\n{'='*80}")
print("EXPORTING TO EXCEL")
print(f"{'='*80}\n")

excel_file = 'llm_performance_statistics.xlsx'

# Prepare data for Excel
excel_data = stats_df.copy()

# Round percentages to 2 decimal places
excel_data['Mean_Recall_%'] = excel_data['Mean_Recall_%'].round(2)
excel_data['Std_Dev_%'] = excel_data['Std_Dev_%'].round(2)
excel_data['Median_%'] = excel_data['Median_%'].round(2)

# Round raw values to 4 decimal places
excel_data['Mean_Recall'] = excel_data['Mean_Recall'].round(4)
excel_data['Std_Dev'] = excel_data['Std_Dev'].round(4)
excel_data['Median_Recall'] = excel_data['Median_Recall'].round(4)

# Select and order columns for Excel
excel_columns = [
    'Model',
    'N_Papers',
    'Mean_Recall_%',
    'Std_Dev_%',
    'Count_100%',
    'Count_0%',
    'Median_%',
    'Mean_Recall',
    'Std_Dev',
    'Median_Recall'
]

excel_export = excel_data[excel_columns]

# Write to Excel with formatting
with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
    excel_export.to_excel(writer, sheet_name='Performance_Statistics', index=False)
    
    # Get worksheet
    worksheet = writer.sheets['Performance_Statistics']
    
    # Format column widths
    worksheet.column_dimensions['A'].width = 30  # Model
    worksheet.column_dimensions['B'].width = 12  # N_Papers
    for col in ['C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']:
        worksheet.column_dimensions[col].width = 15
    
    # Bold header row
    for cell in worksheet[1]:
        cell.font = cell.font.copy(bold=True)

import os
print(f"✓ Exported to: {os.path.abspath(excel_file)}")
print(f"  Sheet: Performance_Statistics")
print(f"  Rows: {len(excel_export)}")
print(f"  Columns: {len(excel_columns)}")
print(f"\n{'='*80}")
print("✓ DONE!")
print(f"{'='*80}")
