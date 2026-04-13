import os
import pandas as pd

file_path = "/Users/prakash.sherekar/Documents/employees.csv"    

if os.path.exists(file_path):
    print(f"File is available: {file_path}")
    try:
        df = pd.read_csv(file_path)
        #Common DataFrame Operations : Initial Inspection and Exploration:
        print ('\ndf.head() : Displays the first 5 rows of the DataFrame (or a specified number). This gives you a quick look at the data structure and some sample values.')
        print(df.head())      # List of column names. 

        print('\ndf.tail() : Displays the last 5 rows of the DataFrame. Useful for checking how the data ends.')
        print(df.tail())

        print('\ndf.info Provides a concise summary of the DataFrame, including the number of rows, columns, data types of each column, and the number of non-null values. This is crucial for understanding data completeness and types.')
        print(df.info())

        print('\ndf.columns Returns an Index object containing the names of all the columns.')
        print(df.columns) # List of column names

        print('\ndf.shape Returns a tuple representing the dimensions of the DataFrame (number of rows, number of columns)')
        print(df.shape)   # (rows, columns)

        #print('\ndf.index Returns the index of the DataFrame (row labels). Often its a simple RangeIndex (0, 1, 2, ...), but it can be more complex')
        #print(df.index())

        print('\ndf.dtypes Returns a Series with the data type of each column.')
        print(df.dtypes)  # Data types of columns

        print('\nAvg salary')
        print(df['Salary'].mean()) # Average salary
        
        print('\ndf.describe Generates descriptive statistics of the numerical columns in the DataFrame, including count, mean, standard deviation, minimum, maximum, and quartiles')
        print(df.describe)

        print('\nYou can also include non-numerical columns with df.describe(include=\'all\')')
        print(df.describe(include='all'))

        print('\ndf.values Returns a NumPy array representing the data in the DataFrame (without the index and column labels)')
        print(df.values)

        #Common DataFrame Operations : Basic Data Selection and Filtering:
        print('\nSelect single column as a Pandas series')
        print(df['EmployeeID'])

        print('\nSelect multiple columns as a Pandas series')
        print(df[['EmployeeID','Name','Department']])

        print('Filtering Rows')
        emp_info = df[(df['Salary']>50000) & (df['Department']=='IT')]
        print(emp_info)

        #Writing to CSV / Excel
        #emp_info.to_csv("high_salary_employee.csv", index=False)

        print('\nFilters rows where a columns value is in a list of values.\n')
        emp_info_1 = df[df['Department'].isin(['IT','HR'])]
        print(emp_info_1,'\n')

        #Selecting Rows and Columns by Label or Position:
        #Selects data by label (row name and column name). You can use slices as well 
        emp_loc = df.loc[:2, 'Salary']
        print(emp_loc)

        #Selects data by integer position (0-based index). You can also use slices 
        emp_iloc = df.iloc[:2,1]
        print(emp_iloc)

        #Data Type Conversion:
        df['JoiningDate'].astype(str)

        #Renaming Columns:
        df = df.rename(columns={'EmployeeID' : 'EmpId'})

        #Basic Data Manipulation:
        #Adds a new column with a constant value
        #df['Bonus']= df['Salary'] * 2

        #Applying Functions:
        #print(df['Name'].apply())

        #grouping data
        # Group by Department and get average Salary
        dept_avg = df.groupby("Department")["Salary"].mean()
        print(dept_avg)


        #print(df.head)  # Data types of columns

    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
    except UnicodeDecodeError as e:
        print(f"Error: Could not decode the CSV file. Please check the encoding. Details: {e}")
    except FileNotFoundError: # Although the initial check should prevent this, it's good practice within the try block for read_csv
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred while reading the CSV: {e}")

        
else:
    print("No")

