fx = {"Zombifying":"Zombifiant","Shrinking":"Rapetissant","Long faced":"Visage allongé","Explosive":"Explosif","Electrifying":"Électrisant","Cyclopean":"Cyclopéen","Anti-Gravity":"Antigravité","Anti-gravity":"Antigravité","Tropic Thunder":"Tropic Thunder","Thought-Provoking":"Cérébral","Schizophrenic":"Schizophrène","Lethal":"Mortel","Jennerising":"Jennerisant","Glowie":"Phosphorescent","Bright-Eyed":"Yeux brillants","Spicy":"Épicé","Slippery":"Glissant","Seizure-Inducing":"Convulsif","Laxative":"Laxatif","Foggy":"Brumeux","Balding":"Calvitie","Athletic":"Athlétique","Toxic":"Toxique","Sneaky":"Furtif","Sedating":"Sédatif","Gingeritis":"Rouquinite","Energizing":"Énergisant","Disorienting":"Désorientant","Calorie-Dense":"Calorique","Smelly":"Puant","Refreshing":"Rafraîchissant","Paranoia":"Paranoïa","Munchies":"Fringale","Focused":"Concentré","Euphoric":"Euphorique","Calming":"Apaisant","Glowing":"Lumineux"}
fixed = {1:"Prêt quand tu veux",2:"T'es un petit dealer du Sud.",3:"Dans une nouvelle ville, sans thunes, sans came et sans contacts.",4:"Tu connais qu'une seule façon de te faire du fric. Au boulot.",5:"On passe...",6:"Fais voir...",7:"Merci",8:"=",9:"Pas mal",10:"Un seul échantillon de produit suffit.",11:"C'est de la bonne. Je te recontacte",12:"Viens par là, tu vas te faire fouiller",13:"Standard",14:"Pseudoéphédrine en comprimés de qualité standard. Un précurseur courant de la meth.",15:"Camping-car (à toi)",16:"18 h - 6 h",17:"16 h - 5 h",18:"6 h - 20 h",19:"Une seconde...",170:"Mme Ming",171:"Mme"}
keys = open('keys_03.txt',encoding='utf-8').read().split('\n')[:-1]
out=[]
for i,k in enumerate(keys,1):
    if i in fixed: t=fixed[i]
    elif k.lstrip('• ').strip() in fx:
        name=k.lstrip('• ')
        pre=k[:len(k)-len(name)]
        t=pre+fx[name.strip()]
    else: t='='
    out.append(f'{i}|{t}')
open('tr_03.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
