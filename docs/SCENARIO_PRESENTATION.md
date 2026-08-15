SCENARIO DE PRESENTATION - VOZONGO 2035

Bonjour, je presente Vozongo 2035, un prototype d'aide au triage neurologique pour les zones rurales de Madagascar.

Le probleme vise est simple : dans certains postes de sante, le personnel peut rencontrer des patients avec des signes neurologiques, mais sans neurologue disponible sur place. Le but de Vozongo n'est pas de poser un diagnostic medical. Le systeme aide seulement a prioriser le patient : stable, modere ou urgent.

Le prototype fonctionne localement. Il utilise des donnees EEG synthetiques pour ne pas manipuler de vraies donnees medicales. Le signal est analyse avec un Segment Tree afin de detecter les pics d'amplitude par intervalle. Ensuite, le score obtenu est classe avec une logique de triage. Pour les cas moderes ou urgents, le systeme utilise Dijkstra pour suggerer les neurologues disponibles les plus proches.

Je montre maintenant le site web statique. Il permet de choisir un patient, de lancer une analyse EEG synthetique, puis d'afficher le score, la categorie et la recommandation.

Ensuite, je lance le scenario terminal avec python -m app. Ce scenario execute tout le pipeline : patient, EEG, score, triage, neurologues et export PDF.

Enfin, je lance les tests unitaires. Ils permettent de verifier que les modules principaux fonctionnent : analyse EEG, triage, Dijkstra, recherche, synchronisation simulee, PDF et pipeline complet.

La limite principale est que les signaux EEG sont synthetiques. Le prototype demontre donc une architecture et des algorithmes, mais pas une validation medicale reelle.



