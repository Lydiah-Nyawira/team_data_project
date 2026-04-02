import pandas as pd
import os

data_folder = "data"
template_file = "Model1.xlsx"
output_file = "output/processed_teams.xlsx"

os.makedirs("output", exist_ok=True)

template_df = pd.read_excel(template_file)
template_columns = template_df.columns.tolist()

merged_df = pd.DataFrame(columns=template_columns)

for file in os.listdir(data_folder):
    if file.endswith(".xlsx"):
        file_path = os.path.join(data_folder, file)
        team_df = pd.read_excel(file_path)
        team_df = team_df[template_columns]
        team_df = team_df.dropna(subset=['Team Name'])
        merged_df = pd.concat([merged_df, team_df], ignore_index=True)

merged_df.to_excel(output_file, index=False)
print(f"Processed file saved to {output_file}")