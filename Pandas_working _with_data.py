import pandas as pd
# xlsx_path = "CustomerLoyaltyProgram.csv"
# df = pd.read_csv(xlsx_path)
# print(df)
                #        **********************************************
                #        CREATING MY OWN DATAFREAMES FROM  DICTIONARIES
                #        **********************************************
# food_dict = { 'fruits' : ['apples', 'cherry', 'grapes'],
#         'vegetables':['kales', 'spinach', 'cabbage'],
#         'Meat':['pork', 'beef', 'mutton']
#         }
# food_df = pd.DataFrame(food_dict)
# print(food_df)
# veges = food_df[['vegetables']]
# print(veges)
 
students_dict = {"Name": ["Amina", "Brian", "Carol", "David"],
                "Age": [20, 22, 19, 21],
                "Marks": [75, 82, 68, 90]}
students_df = pd.DataFrame(students_dict)
Names = students_df[['Name']]
print(Names)

#Accessing the first element (from the first row and the first column)
print(students_df.iloc[0,0])

# slicing using iloc()
print(students_df.iloc[0:2,0:3])

#finding unique elements using the unique () method
print(students_df['Age'].unique())

#accessing a column
x = students_df[['Marks', 'Age']]
print(x)