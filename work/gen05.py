import re
ranks={"Street Rat":"Rat des rues","Hoodlum":"Voyou","Peddler":"Revendeur","Hustler":"Magouilleur","Enforcer":"Homme de main","Shot Caller":"Caïd","Block Boss":"Boss du quartier","Underlord":"Seigneur de l'ombre","Baron":"Baron","Kingpin":"Parrain","Bagman":"Porteur"}
win={"12:00 AM and 6:00 AM":"entre 0 h et 6 h","6:00 AM and 12:00 PM":"entre 6 h et midi","12:00 PM and 6:00 PM":"entre midi et 18 h","6:00 PM and 12:00 PM":"entre 18 h et minuit"}
intro={"Good!! I'll see u":"Cool !! On se voit <b>$1</b>","Great, I'll meet you":"Parfait, on se retrouve <b>$1</b>","Alright cool, I'll meet you":"OK cool, on se retrouve <b>$1</b>","Ok, I'll meet you":"OK, on se retrouve <b>$1</b>","Sick as, I'll meet you":"Trop stylé, on se retrouve <b>$1</b>","Hell yeah my friend, I'll meet you":"Grave mon pote, on se retrouve <b>$1</b>","Cheers bro, I'll meet you":"Merci frérot, on se retrouve <b>$1</b>","Sweet as homie, I'll meet you":"Trop bien poto, on se retrouve <b>$1</b>"}
T="""1|Merci bien poto
2|Allez, on y va
3|Pas mal, je t'enverrai un message un de ces quatre
4|En fait, laisse tomber
5|Prêt quand tu veux, poto
6|Merci mon gars
7|OK
8|Que la fête commence
9|Génial, merci !
10|Ah, OK
11|Enfin
12|Ouais ??
13|T'as ce qu'il faut ?
14|Ooooh ouais
15|Finissons-en
16|Cool
17|T'inquiète
18|Trop bien !
19|Au top, mon gars
20|Allez, on fait ça
21|T'es enfin prêt ?
22|OK, ça marche. À quelle heure ?
23|J'imagine que ça me va. Quand ?
24|Salut toi 
25|Non merci. Je vais voir ailleurs
26|Non !! Laisse tomber
27|C'est pas mon truc
28|J'aime pas trop ça...
29|Arrête !
30|Oh putain, il m'en faut encore. Je t'envoie un texto
31|Pas mal... Je t'envoie un message
32|T'es malade ?! Non merci
33|T'es fou ? Non merci
34|Je crois pas, non. Laisse tomber
35|Hmmmmm BON, OK. Quand ?
36|NON !!! Laisse tomber
37|OK. À quelle heure tu veux qu'on se voie ?
70|derrière Thompson Construction & Demo
71|Derrière Thompson Construction & Demo
72|Derrière la pizzeria Sauerkraut Supreme
73|derrière la pizzeria Sauerkraut Supreme
74|Terrain de basket
75|au terrain de basket
76|Derrière Taco Ticklers
77|derrière Taco Ticklers
78|À côté du barbier
79|à côté du barbier
80|À côté du Bud's Bar
81|à côté du Bud's Bar
82|Devant le motel
83|devant le motel
84|Derrière Hyland Range
85|derrière le stand de tir de Hyland
86|Conteneurs près de Sauerkraut Supreme
87|derrière les conteneurs près de Sauerkraut Supreme
88|Front de mer nord
89|sur le front de mer nord
90|au skatepark
91|Sous le pont ouest
92|sous le pont ouest
93|Derrière le Gas-Mart ouest
94|derrière le Gas-Mart ouest
95|sur le chantier ouest
96|Chantier
97|À côté de la statue du parc ouest
98|à côté de la statue du parc ouest
99|Derrière le chantier
100|derrière le chantier
101|Kiosque
102|Derrière la banque
103|derrière la banque
104|derrière la banque
105|Ruelle derrière Top Tattoo
106|ruelle derrière Top Tattoo
107|Bâtiment gris des docks
108|Derrière la caserne
109|derrière la caserne
110|Quai ouest
111|quai ouest
112|Derrière le cabinet médical
113|derrière le cabinet médical
114|Devant l'appart n° 2 de l'immeuble marron
115|devant l'appart n° 2 de l'immeuble marron
116|Ruelle derrière l'épicerie
117|sur le mur extérieur est de Taco Ticklers
118|Sur le mur extérieur est de Taco Ticklers
119|sur le quai ouest
120|Sur le quai ouest
121|sur le quai à l'ouest de l'entrepôt
122|Sur le quai à l'ouest de l'entrepôt
123|sur le quai près du restaurant français
124|derrière le garage auto
125|Derrière le garage auto
126|Passerelle sud
127|sous l'extrémité sud de la passerelle
128|Mur extérieur de Taco Ticklers
129|dans le canal central près de la station de lavage
130|T'es en état d'arrestation !
131|Derrière Randy's Bait & Tackle
132|dans la ruelle derrière Top Tattoo
133|la ruelle derrière Top Tattoo
134|Derrière le diner
135|derrière le diner
136|Entrepôt en briques des docks
137|entrepôt en briques des docks
138|Derrière le Crimson Canary
139|derrière le Crimson Canary
140|derrière l'accueil du motel
141|Derrière l'accueil du motel
142|À côté du centre médical
143|à côté du centre médical
144|Cimetière
145|au cimetière
146|À côté du parking
147|à côté du parking
148|Quai près du restaurant français
149|quai près du restaurant français
150|Derrière les conteneurs des docks
151|derrière les conteneurs des docks
152|Camping-car détruit
153|camping-car détruit
154|Derrière Ray's Realty
155|derrière Ray's Realty
156|Derrière Thrifty Threads
157|derrière Thrifty Threads
158|Parc résidentiel
159|parc résidentiel
160|Derrière la maison verte
161|derrière la maison verte
162|Derrière le casino
163|Derrière le casino
164|derrière le casino
165|Ruelle à côté de HAM Legal Services
166|ruelle à côté de HAM Legal Services
167|Derrière le bureau de poste
168|derrière le bureau de poste
169|Derrière le concessionnaire
170|derrière le concessionnaire
171|À côté du tribunal
172|à côté du tribunal
173|dans le parking à côté du casino
174|Dans le parking à côté du casino
175|Derrière Handy Hank's
176|derrière Handy Hank's
177|Derrière le prêteur sur gages
178|derrière le prêteur sur gages
179|À côté du camping-car détruit
180|au parc résidentiel
181|dans la ruelle à côté de HAM Legal Services
182|devant l'entrepôt en briques des docks
183|au bâtiment gris des docks
184|dans la ruelle derrière l'épicerie
229|DISPO AU RANG REVENDEUR $1
230|DISPO AU RANG HOMME DE MAIN $1
231|DISPO AU RANG MAGOUILLEUR $1
232|Inventaire de $1
233|Salut patron, t'as besoin de quoi ?
234|Comment je t'assigne des clients ?
235|Tu peux m'assigner des clients avec l'appli de gestion des dealers sur ton téléphone.
236|Je viens récupérer les gains <color=#54E717>($1 $)</color>
237|J'ai besoin d'échanger des objets
238|Pose le <color=#4CB0FF>produit emballé</color> ici et le dealer le vendra aux clients assignés
239|Utilise l'<color=#88CBFF>appli de gestion des dealers</color> pour assigner des clients aux dealers.
240|Merci patron
241|OK, je veux bien dealer pour toi, mais y'a une prime d'embauche de <color=#54E717>$1 $</color>, et je prends <color=#54E717>$2</color> sur chaque vente. Deal ?
242|Deal (<color=#54E717>500 $</color>)
243|Bonjour, qu'est-ce que je peux faire pour vous ?
244|Je voudrais acheter un commerce
245|Je voudrais acheter une propriété
246|Excellente idée ! Quel commerce vous intéresse ?
247|La laverie
248|Le bureau de poste
249|La station de lavage
250|Ravi de l'entendre. Quelle propriété vous intéresse ?
251|L'entrepôt des docks
252|La grange
253|Le bungalow
254|Le box de stockage chez Stash & Dash
255|Box de stockage
256|D'accord, faites-moi signe si vous changez d'avis.
257|Félicitations ! Le commerce est maintenant à votre nom.
258|Gérer le commerce
259|Délai de blanchiment
260|Gestion du commerce
261|12 h
262|24 h
263|Total actuel
264|Blanchir
265|Toutes les opérations de blanchiment en cours
266|Commerce
267|Montant
268|Temps restant
269|Aucune opération de blanchiment en cours
270|Nouvelle opération de blanchiment
271|$1 heures
272|Parfait, la propriété est maintenant à votre nom.
273|Taco Ticklers ? Les paiements se font depuis votre solde en ligne.
274|station de lavage ? Les paiements se font depuis votre solde en ligne.
275|bureau de poste ? Les paiements se font depuis votre solde en ligne.
276|bungalow ? Les paiements se font depuis votre solde en ligne.
277|grange ? Les paiements se font depuis votre solde en ligne.
278|laverie ? Les paiements se font depuis votre solde en ligne.
279|entrepôt des docks ? Les paiements se font depuis votre solde en ligne.
280|Taco Ticklers (à toi)
281|Station de lavage (à toi)
282|Laverie (à toi)
283|Entrepôt des docks (à toi)
284|Bungalow (à toi)
285|Grange (à toi)
286|Il te faut au moins 10 $ en liquide pour blanchir.
287|Tu viens avec moi !
288|EN ÉTAT D'ARRESTATION
289|Les flics sont dans le coin !
290|RECHERCHÉ
291|RECHERCHÉ MORT OU VIF
292|ENQUÊTE EN COURS
293|Menottage...
294|Amende de $1 $ ($2 $ payés, pas assez de liquide)
295|Amende de $1 $ (payée en liquide)
296|$1 drogues de faible gravité confisquées
297|$1 drogues de gravité moyenne confisquées
298|$1 drogues de forte gravité confisquées
299|$1 possession de drogue de forte gravité
300|$1 possession de drogue de gravité moyenne"""
fixed={int(a):b for a,b in (l.split('|',1) for l in T.split('\n'))}
keys=open('keys_05.txt',encoding='utf-8').read().split('\n')[:-1]
out=[]
for i,k in enumerate(keys,1):
    if i in fixed: t=fixed[i]
    elif k.startswith('sr:"') and 'between' in k:
        pre=k[4:k.index(' <b>')]
        w=re.search(r'between (.+?)\\?\.?"$',k).group(1)
        t=f"{intro[pre]} {win[w]}."
    elif k in ranks: t=ranks[k]
    else:
        m=re.match(r'r:"\^(Unlocks at )?(<color\\=#2DB92D>)?(.+?) ?\s*\(\[IVX\]\+\)(</color>)?\$"$',k)
        if not m: raise SystemExit(f'manque {i}: {k}')
        r=ranks[m.group(3).strip()]
        core=f'<color=#2DB92D>{r} $1</color>' if m.group(2) else f'{r} $1'
        t=('Se débloque au rang '+core) if m.group(1) else core
    out.append(f'{i}|{t}')
open('tr_05.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
