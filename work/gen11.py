import re,glob
known={}
for kf in sorted(glob.glob('keys_*.txt')):
    idx=kf[5:7]
    try: tr=dict(l.split('|',1) for l in open(f'tr_{idx}.txt',encoding='utf-8').read().split('\n') if l)
    except FileNotFoundError: continue
    for i,k in enumerate(open(kf,encoding='utf-8').read().split('\n')[:-1],1):
        t=tr.get(str(i))
        if t and t!='=': known.setdefault(k,t)
extra={"Central canal":"Canal central","Behind casino":"Derrière le casino","Behind Handy Hanks's":"Derrière Handy Hank's"}
known.update(extra)
cloth={"Vest":"Gilet","T-Shirt":"T-shirt","Tactical Vest":"Gilet tactique","Speed Dealer Shades":"Lunettes Speed Dealer","Sneakers":"Baskets","Small Round Glasses":"Petites lunettes rondes","Skirt":"Jupe","Sandals":"Sandales","Rectangle Frame Glasses":"Lunettes à monture rectangulaire","Porkpie Hat":"Chapeau pork pie","Overalls":"Salopette","Long Skirt":"Jupe longue","Legend Sunglasses":"Lunettes de soleil Legend","Shorts Jeans":"Short en jean","Jeans":"Jean","Gloves":"Gants","Flats":"Ballerines","Flat Cap":"Casquette plate","Flannel Shirt":"Chemise en flanelle","Fingerless Gloves":"Mitaines","Dress Shoes":"Chaussures de ville","Cowboy Hat":"Chapeau de cow-boy","Combat Boots":"Rangers","Collar Jacket":"Veste à col","Chef Hat":"Toque de chef","Cargo Pants":"Pantalon cargo","Cap":"Casquette","Button-Up Shirt (Rolled)":"Chemise boutonnée (manches retroussées)","Button-Up Shirt":"Chemise boutonnée","Bucket Hat":"Bob","Blazer":"Blazer","Belt":"Ceinture","Apron":"Tablier"}
T="""1|Anthracite
2|Gris foncé
3|Gris clair
4|Rouge terne
5|Bob
6|T-shirt col en V
7|Chemise boutonnée (manches retroussées)
8|Col en V
9|T-shirt avec un col en forme de V.
11|Torse au chaud, bras au frais.
13|C'est un t-shirt.
16|Un gilet qui a l'air bien costaud. Par contre, il arrête pas vraiment les balles.
19|Des lunettes louches pour des gens louches.
21|Des baskets à lacets.
24|Pour quand tu veux utiliser que 20 % de ta vue.
26|Du tissu en forme de tube.
27|C'est stylé ET pratique !
29|Des chaussures très stylées et polyvalentes.
32|Des lunettes à monture rectangulaire.
35|Indispensable pour tout futur parrain.
37|Un pantalon qui monte jusqu'aux épaules.
40|Du long tissu en forme de tube. Un vêtement vraiment osé si t'es mormon.
43|Des lunettes de soleil que seules les légendes peuvent porter.
45|Short en jean
46|Une abomination abjecte.
48|Le pantalon classique.
50|Des gants.
52|Des ballerines, portées surtout par les femmes, mais un homme peut aussi les porter.
55|Une casquette sur laquelle quelqu'un a roulé.
58|La chemise préférée des critiques musicaux d'internet.
61|Des gants sans doigts.
64|Des chaussures de ville bien brillantes et classes.
67|Un chapeau de cow-boy, yeehaw.
70|De gros godillots bien costauds.
73|Une veste au col relevé.
76|Le couvre-chef traditionnel du chef. Parfait pour y planquer un rongeur.
79|Pantalon cargo avec plein de poches (décoratives).
81|Casquette classique et intemporelle.
84|Une chemise boutonnée aux manches retroussées pour de bon.
87|Un choix raffiné pour couvrir ton corps dégueulasse.
90|Ressemble pas vraiment à un seau.
92|Blazer/veste de sport/costard, qui connaît la différence ?
94|Très pratique pour tenir ton pantalon.
96|Tablier.
97|Cœur
98|Toile d'araignée
99|Weed
100|Paix
101|Alien
102|Épée
103|Oiseau
104|Œuf
105|Tête de mort
106|Larme
107|Croix sur le front
108|Tribal
165|$1Docks, devant l'entrepôt en briques des docks
168|$1, dans la ruelle derrière l'épicerie
169|$1, à Downtown, derrière le diner."""
fixed={int(a):b for a,b in (l.split('|',1) for l in T.split('\n'))}
keys=open('keys_11.txt',encoding='utf-8').read().split('\n')[:-1]
out=[]
for i,k in enumerate(keys,1):
    if i in fixed: t=fixed[i]
    elif k.startswith('sr:"'):
        name=re.match(r'sr:"(.+?) \(\.\+\)\$"$',k).group(1)
        t=f'{cloth[name]} $1'
    elif k.startswith('r:(.*), '):
        place=k[8:]
        tt=known.get(place) or known.get(place[0].upper()+place[1:])
        if not tt: raise SystemExit(f'lieu inconnu {i}: {place}')
        t='$1, '+tt[0].lower()+tt[1:]
    elif re.fullmatch(r'[A-Za-z_]+',k): t='='
    else: raise SystemExit(f'manque {i}: {k}')
    out.append(f'{i}|{t}')
open('tr_11.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
