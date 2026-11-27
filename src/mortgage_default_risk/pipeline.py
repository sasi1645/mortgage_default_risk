import pandas as pd
from mortgage_default_risk.features import STATIC_COLUMNS,STATIC_CATEGORICAL_COLUMNS,QUARTERS
from mortgage_default_risk.loader import list_part_files,PROCESSED_DIR
from mortgage_default_risk.cleaning import clean_origination_columns,clean_time_labels,each_loan_first_row

def build_origination_quarter(quarter:str)->pd.DataFrame:
    origination_quarter = []
    paths = list_part_files(quarter)
    cols = STATIC_COLUMNS + ['reporting_period','loan_age']
    for path in paths:
        data = pd.read_parquet(path,columns=cols,)
        data_time = clean_time_labels(data)
        data_clean_origin = clean_origination_columns(data_time)
        data_each_row = each_loan_first_row(data_clean_origin)
        origination_quarter.append(data_each_row)
    data_concat = pd.concat(origination_quarter)
    origination_data = each_loan_first_row(data_concat)
    origination_data[STATIC_CATEGORICAL_COLUMNS] = origination_data[STATIC_CATEGORICAL_COLUMNS].astype('category')
    return origination_data

def build_origination_table(quarters:list[str]=QUARTERS)->pd.DataFrame:
    quarter_table = []
    for quarter in quarters:
        data = build_origination_quarter(quarter)
        quarter_table.append(data)
    table_concat = pd.concat(quarter_table)
    table_concat[STATIC_CATEGORICAL_COLUMNS] = table_concat[STATIC_CATEGORICAL_COLUMNS].astype('category')
    table_data = table_concat[table_concat['loan_age']<=2]
    table_data.to_parquet(PROCESSED_DIR / "origination.parquet", index=False)
    return table_data