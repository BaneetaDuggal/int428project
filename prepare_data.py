import pandas as pd

fake = pd.read_csv("data/Fake.csv", nrows=5000)
true = pd.read_csv("data/True.csv", nrows=5000)

fake['label'] = 0
true['label'] = 1

df = pd.concat([fake, true])
df = df[['text', 'label']]

df.to_csv("data/fake_news.csv", index=False)

print("✅ Small dataset created")