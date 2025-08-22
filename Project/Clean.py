import pandas as pd
import numpy as np

titanic = pd.read_csv("titanic.csv")

# print(titanic.head())
# print(titanic.tail())
# print(titanic.info())

# print(titanic.describe())

# print(titanic.shape)
# print(titanic.columns)
# print(titanic.isnull().sum())



# ------------------->     fill emppty age values

# titanic['Age'].fillna(titanic['Age'].median(), inplace=True)

# print(titanic['Age'].head(50))

#  ------------------------>  fill embarked

# titanic['Embarked'].fillna(['Embarked'].mean(), inplace=True)

# print(titanic['Embarked'])

#   --------------------------------->>    Deleting column

# titanic.drop('Cabin',axis=1,inplace=True)

# print(titanic)
  
#  ------------------------------------->  changing categorial to numerical    -->> Male--1    female--0   <<-------------

# titanic['Sex']  = titanic['Sex'].map({"male":1, "female":0})
# print(titanic)

# --------------------------------->        Encoding ||^

# print(pd.get_dummies(titanic["Embarked"]))

# embarked_dummies = pd.get_dummies(titanic['Embarked'], prefix='Embarked')
# df = pd.concat([titanic, embarked_dummies], axis=1)

# print(df)


# ------------------------------------->>      Exploratory Data Analysis (EDA)    <<-----------------------------------------

# print(titanic['Fare'].sum())
# print(titanic["Survived"].mean())

# print(titanic.groupby('Sex')['Survived'].mean())
# print(titanic.groupby('Pclass')['Survived'].mean())

# # --------->>>>>>>>  Numpy
# print(np.mean(titanic['Survived']))
# print(np.mean(titanic['Age']))
# print(np.median(titanic['Fare']))
# print(np.std(titanic['Fare']))



#   ------------------------------------------->>>>>   Data Selection & Indexing    <<<<<---------------------------

# filtering = titanic[titanic['Fare']> 10]

# print(filtering.sort_values(by="Fare", ascending=True))

# 
# print(titanic[(titanic["Survived"]==1 )& (titanic["Pclass"]==1) ])


#   ------------------------------------------------->>>>>     Feature Engineering       <<<<<< --------------------------------

# titanic['FamilySize'] = titanic['SibSp'] + titanic['Parch']+1
# titanic['IsAlone'] = (titanic['FamilySize'] == 1).astype(int)
# print(titanic['FamilySize'])

# print(titanic['IsAlone'])

# titanic['AgeGroup'] = pd.cut(titanic['Age'], bins=[0,12,18,50,80], labels=['Child','Teen','Adult','Senior'])

# print(titanic['AgeGroup'])

# ----------------------------------->>>    Aggregation & Grouping        <<<----------------------------------

# print(titanic.groupby('Pclass')['Fare'].mean())



# ----------------------------------->>>    Sorting & Ranking        <<<----------------------------------

# print(titanic.sort_values('Fare', ascending=False).head(10))

# print(titanic[titanic['Survived']==1].sort_values('Age').head(5))







# -------------------------------------------------------- >>>>>       NumPy Operations       <<<<< ----------------------------------



# ages = titanic['Age'].to_numpy()
# print(ages)


# fares = titanic['Fare'].to_numpy()
# norm_fares = (fares - np.mean(fares)) / np.std(fares)
# print(fares)
# print(norm_fares)


# male_survival = np.mean(titanic[titanic['Sex']=='male']['Survived'])
# female_survival = np.mean(titanic[titanic['Sex']=='female']['Survived'])


# print(male_survival)
# print(female_survival)




#   --------------------------------------->>>>   finding partiular string    <<<<<----------------------

jack_passengers = titanic[titanic['Name'].str.contains("Rose", case=False, na=False)]

print(jack_passengers)
