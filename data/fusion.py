import pandas as pd
from sklearn.utils import shuffle

# 1. Chargement des deux fichiers
# On ne garde que la colonne 'tweet' car le reste (id, date, user...) ne sert pas à détecter l'émotion.
df_dep = pd.read_csv("data/depressif.csv", usecols=['tweet'])
df_norm = pd.read_csv("data/normal.csv", usecols=['tweet'])


# 2. Création des labels (C'est là qu'on dit à l'IA qui est qui)
df_dep['label'] = 1   # 1 = Dépression
df_norm['label'] = 0  # 0 = Normal

# 3. Renommage pour uniformiser
df_dep = df_dep.rename(columns={'tweet': 'text'})
df_norm = df_norm.rename(columns={'tweet': 'text'})

# 4. Fusion verticale 
df_final = pd.concat([df_dep, df_norm], ignore_index=True)

# 5. Mélange
df_final = shuffle(df_final, random_state=42)

# 6. Vérification
print(f"Fusion terminée !  : {df_final.shape[0]} tweets")


# 7. Sauvegarde du fichier propre
df_final.to_csv("dataset_final.csv", index=False)
print("\n Fichier sauvegardé dans 'dataset_final.csv'.")
