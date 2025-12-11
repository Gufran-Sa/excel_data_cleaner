import pandas as pd

# Load Excel file
df = pd.read_excel('sample_data.xlsx')

# Fill missing values
#keela ulla code ah edhuku disable panni irukom na, output la warning kaatudhu future 3.0 la work aagadhu nu
#why cuz Reason: chained assignment + inplace=True use panradhunaala.
#So namma vera code eludhi irukom idhuku padhila without getting errors.
''' 
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(0, inplace=True)
df['Name'].fillna('Unknown', inplace=True)
df['Email'].fillna('NoEmail', inplace=True)
'''
# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(0)
df['Name'] = df['Name'].fillna('Unknown')
df['Email'] = df['Email'].fillna('NoEmail')

# Rename columns
df.rename(columns={'Name':'Full Name', 'Salary':'Monthly Salary'}, inplace=True)

# Save cleaned Excel
df.to_excel('cleaned_data.xlsx', index=False)

print("Data cleaned and saved as cleaned_data.xlsx")
