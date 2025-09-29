import pandas as pd
import numpy as np

np.random.seed(42)  
n = 1000

age = np.random.choice(range(17, 26), size=n)
age[np.random.choice(n, size=20, replace=False)] = np.random.choice([16, 30], size=20)
gender = np.random.choice(['M', 'F'], size=n)
place_of_origin = np.random.choice(['Urbano', 'Rural', 'Semi-urbano'], size=n, p=[0.5, 0.3, 0.2])

# Variables académicas
high_school_gpa = np.random.normal(3.5, 0.7, size=n)
high_school_gpa = np.clip(high_school_gpa, 0, 5)
high_school_gpa[np.random.choice(n, 15, replace=False)] = np.random.choice([0, 5.5], 15)
admission_test_score = np.random.normal(600, 100, size=n)
admission_test_score = np.clip(admission_test_score, 200, 800)
admission_test_score[np.random.choice(n, 10, replace=False)] = np.random.choice([150, 900], 10)
first_semester_gpa = np.random.normal(3.2, 0.8, size=n)
first_semester_gpa = np.clip(first_semester_gpa, 0, 5)
first_semester_gpa[np.random.choice(n, 15, replace=False)] = np.random.choice([0, 5.5], 15)

# Variables financieras
socioeconomic_level = np.random.choice(['Bajo', 'Medio', 'Alto'], size=n, p=[0.4, 0.4, 0.2])
scholarships = np.random.choice(['Sí', 'No'], size=n, p=[0.3, 0.7])
loans = np.random.choice(['Sí', 'No'], size=n, p=[0.2, 0.8])
financial_aid = np.random.uniform(0, 5000, size=n)

for col in ['high_school_gpa', 'first_semester_gpa', 'gender']:
    idx_null = np.random.choice(n, size=int(0.07*n), replace=False)
    if col in ['high_school_gpa', 'first_semester_gpa']:
        if col == 'high_school_gpa':
            high_school_gpa[idx_null] = np.nan
        else:
            first_semester_gpa[idx_null] = np.nan
    else:
        gender[idx_null] = None

dropout_prob = (
    0.3 * (high_school_gpa < 2.5).astype(float) +
    0.3 * (first_semester_gpa < 2.5).astype(float) +
    0.2 * (socioeconomic_level == 'Bajo').astype(float) +
    0.1 * (scholarships == 'No').astype(float) +
    0.1 * (loans == 'Sí').astype(float)
)
dropout_prob = np.clip(dropout_prob, 0, 1)

dropout = np.array(['Sí' if np.random.rand() < p else 'No' for p in dropout_prob])

# Crear DataFrame
df = pd.DataFrame({
    'age': age,
    'gender': gender,
    'place_of_origin': place_of_origin,
    'high_school_gpa': high_school_gpa,
    'admission_test_score': admission_test_score,
    'first_semester_gpa': first_semester_gpa,
    'socioeconomic_level': socioeconomic_level,
    'scholarships': scholarships,
    'loans': loans,
    'financial_aid': financial_aid,
    'dropout': dropout
})


df.to_csv('student_dropout_synthetic.csv', index=False)

print(df.head())
print(df.describe(include='all'))