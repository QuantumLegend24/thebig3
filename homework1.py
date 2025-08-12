import pandas as pd

df=pd.DataFrame({
    "Name":["Pugsley","Wednesday","Morticia","Gomez","Tyler","Enid"],
    "Age":[15,16,48,51,17,16],
    "Power":["Electrokinesis","Psychic(Raven)","Psychic(Dove)","---","The Hyde","Werewolf(late-bloomer)"]
})

print(df.head(2))
print(df.shape)
print(df.info())
print(df.describe())

print(df["Name"])
print(df["Age"])
print(df["Power"])

print(df["Age"].min())