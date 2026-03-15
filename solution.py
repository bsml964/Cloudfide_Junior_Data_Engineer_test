import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # validation of a new column
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame([])

    # walidation of role
    if not re.fullmatch(r'[a-zA-Z0-9_\s\+\-\*]+', role):
        return pd.DataFrame([])

    # Extract the column names used in 'role'
    used_columns = re.findall(r'[a-zA-Z_]+', role)
    
    for col in used_columns:
        if col not in df.columns or not re.fullmatch(r'[a-zA-Z_]+', col):
            return pd.DataFrame([])

    try:
        new_df = df.copy()
        new_df[new_column] = new_df.eval(role)
        
        return new_df
    except Exception:
        return pd.DataFrame([])