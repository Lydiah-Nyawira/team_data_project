iimport pandas as pd
import os

# Paths
model_file = "Model1.xlsx"
data_folder = "data"
output_folder = "output"

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Load template headers only
model_df = pd.read_excel(model_file).iloc[0:0]

# Loop through team files
for team_file in os.listdir(data_folder):
    if team_file.endswith(".xlsx"):
        team_path = os.path.join(data_folder, team_file)
        team_df = pd.read_excel(team_path)

        # Append team data to template headers
        merged_df = pd.concat([model_df, team_df], ignore_index=True)

        # Drop completely empty columns
        merged_df = merged_df.dropna(axis=1, how='all')

        # Save processed file
        output_file = os.path.join(output_folder, f"processed_{team_file}")
        merged_df.to_excel(output_file, index=False)

        print(f"Processed file saved as: {output_file}")

print("All team files processed successfully!")