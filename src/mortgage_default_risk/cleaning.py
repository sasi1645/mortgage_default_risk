import pandas as pd
from mortgage_default_risk.features import STATIC_NUMERIC_COLUMNS, STATIC_CATEGORICAL_COLUMNS, STATIC_DATE_COLUMNS

def clean_label_columns(data_label:pd.DataFrame)->pd.DataFrame:
    cols = ['loan_age','current_delinquency_status']
    data_label[cols] = data_label[cols].apply(pd.to_numeric,errors="coerce")
    data_label['reporting_period'] = pd.to_datetime(data_label['reporting_period'],format="%m%Y")
    data_label['zero_balance_code'] = data_label['zero_balance_code'].astype('category')
    return data_label

def clean_time_labels(data_time:pd.DataFrame)->pd.DataFrame:
    data_time['loan_age'] = pd.to_numeric(data_time['loan_age'],errors='coerce')
    data_time['reporting_period'] = pd.to_datetime(data_time['reporting_period'],format='%m%Y')
    return data_time

def clean_origination_columns(data_static:pd.DataFrame)->pd.DataFrame:
    data_static[STATIC_NUMERIC_COLUMNS] = data_static[STATIC_NUMERIC_COLUMNS].apply(pd.to_numeric,errors="coerce")
    data_static[STATIC_CATEGORICAL_COLUMNS] = data_static[STATIC_CATEGORICAL_COLUMNS].astype('category')
    data_static[STATIC_DATE_COLUMNS] = data_static[STATIC_DATE_COLUMNS].apply(pd.to_datetime,format="%m%Y")
    return data_static

def each_loan_first_row(data_each_loan_row:pd.DataFrame)->pd.DataFrame:
    data_each_loan_row = data_each_loan_row.sort_values(by='reporting_period')
    data_each_loan_row = data_each_loan_row.drop_duplicates(subset='loan_id',keep='first')
    return data_each_loan_row