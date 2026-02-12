import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    #New column name validation
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame()

    #role validation
    if not re.fullmatch(r' *[a-zA-Z_]+ *[+\-*] *[a-zA-Z_]+ *', role):
        return pd.DataFrame()

    #Verifing existence of columns from role
    column_names = re.findall(r'[a-zA-Z_]+', role)
    if column_names[0] not in df.columns or column_names[1] not in df.columns:
        return pd.DataFrame()

    #Creating new df with an added virtual column
    try:
        new_df = df.copy()
        new_df[new_column] = new_df.eval(role)
        return new_df

    except Exception as e:
        print(repr(e),": ", e)
        return pd.DataFrame()