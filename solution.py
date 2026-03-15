import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    #Validation of a new column
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame([])

    #Validation of allowed characters in 'role'
    if not re.fullmatch(r'[a-zA-Z0-9_\s\+\-\*]+', role):
        return pd.DataFrame([])

    #Extract the column names used in 'role'
    potential_cols = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', role)
    
    for col in potential_cols:
        
        if not col.isdigit():
            if col not in df.columns or not re.fullmatch(r'[a-zA-Z_]+', col):
                return pd.DataFrame([])

    try:
        new_df = df.copy()
        
     
        result = new_df.eval(role)
        new_df[new_column] = result
        
        return new_df
    except Exception:
        return pd.DataFrame([])
