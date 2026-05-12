from extract import extract_data
from transform import clean_data
from transform import feature_engineering
from transform import aggregate_data
from load import load_data
from transform import validate_columns

from analytics import create_sales_summary


print("Iniciando pipeline...")

# EXTRAÇÃO
df = extract_data()

# VALIDAÇÃO
validate_columns(df)

# LIMPEZA
df = clean_data(df)

# FEATURE ENGINEERING
df = feature_engineering(df)

# CARGA NA STAGING
load_data(df)

# CAMADA ANALÍTICA
create_sales_summary()

print("Pipeline finalizado!")