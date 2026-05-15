# **Architecture d'un Agent IA d'Écriture Scientifique de Niveau A\* : Cadrage Stratégique, Modèles Narratifs et Normes de Formatage LaTeX**

L'automatisation de la rédaction de manuscrits scientifiques de très haut niveau, ciblant les conférences de rang A\* en intelligence artificielle (NeurIPS, ICML, ICLR) ainsi que les revues et conférences majeures en économie financière (American Finance Association \- AFA, Western Finance Association \- WFA, Journal of Finance), représente un défi d'ingénierie complexe. La conception d'un agent d'intelligence artificielle (ou "Skill") capable de naviguer dans ces eaux exige bien plus qu'une simple génération de texte fluide. Le système doit intégrer une orchestration modulaire capable de s'adapter aux paradigmes épistémologiques et aux normes de publication diamétralement opposés de ces deux disciplines. La rigueur mathématique, la modélisation empirique et la stratégie d'identification causale doivent être encodées dans les instructions fondamentales du système. Ce rapport détaille l'architecture système requise pour ce Skill, l'intégration des modèles narratifs issus de publications canoniques, les distinctions fondamentales entre les normes de l'intelligence artificielle et celles de la finance, ainsi que les exigences de formatage typographique LaTeX les plus strictes.

## **Déploiement Stratégique et Architecture Modulaire du Skill**

L'architecture d'un agent IA destiné à la rédaction scientifique ne peut reposer sur un modèle de génération monolithique. Pour qu'un agent puisse rédiger, critiquer de manière autonome et formater un papier de recherche sans succomber aux hallucinations ni dériver de la structure académique attendue, son architecture doit être strictement modulaire et déterministe.

Le cadre opérationnel s'appuie sur un modèle de divulgation et d'exécution à trois niveaux : la Découverte, l'Activation et l'Exécution.1 Lors de la première phase, l'agent global analyse les métadonnées pour identifier la pertinence du Skill. Une fois l'activation déclenchée par une requête pertinente de l'utilisateur, l'agent charge l'intégralité du fichier d'instructions principal dans sa fenêtre de contexte, assimilant ainsi sa philosophie fondamentale.1 Enfin, la phase d'exécution permet au système de naviguer de manière ciblée dans ses dossiers internes pour accomplir les tâches de rédaction, de validation ou de formatage. L'arborescence requise pour garantir cette exécution déterministe est structurée de la manière suivante :

.

├── assets

│ ├── examples

│ │ ├── critic\_output\_example.json

│ │ ├── recommendation\_output\_example.json

│ │ ├── tuning\_input\_example.json

│ │ └── tuning\_output\_example.json

├── prompts

│ ├── critic\_system\_prompt.txt

│ ├── recommendation\_system\_prompt.txt

│ └── tuning\_system\_prompt.txt

├── schemas

│ ├── critic\_output.schema.json

│ ├── recommendation\_output.schema.json

│ └── tuning\_output.schema.json

├── validators

│ ├── orchestrator.py

│ └── validate\_outputs.py

├── README.md

├── references

│ ├── critique-remediation.md

│ ├── format-logs.md

│ ├── format-soumission.md

│ ├── recommandation-action.md

│ └── tuning-sensibilite.md

└── SKILL.md

Le fichier SKILL.md agit comme le noyau cognitif du système.1 Ce document, qui comporte généralement plusieurs milliers de tokens, définit les principes directeurs de l'agent. Le principe premier est la proactivité : l'agent doit livrer des brouillons complets et itérer sur la base des retours, plutôt que de poser des questions ouvertes à un chercheur supposé très occupé, à moins qu'il ne fasse face à des ambiguïtés majeures nécessitant une directive claire.3 Un autre principe inviolable dicté par ce fichier central est l'interdiction absolue d'halluciner des citations. Étant donné que les modèles génératifs présentent un taux d'erreur historiquement élevé dans la création de références académiques, l'agent est programmé pour formater correctement les espaces de citations mais doit s'appuyer sur des recherches documentaires vérifiées ou des bases de données bibliographiques fournies par l'utilisateur (comme des fichiers .bib validés) pour l'intégration des métadonnées réelles.3 Le fichier central stipule également qu'un article n'est pas une simple collection d'expériences, mais un récit unifié où chaque expérience doit explicitement soutenir une revendication centrale formulée en une seule phrase.3

Le dossier prompts/ décompose le travail de l'agent en trois personnalités ou sous-routines distinctes. Le fichier critic\_system\_prompt.txt instruit le système d'adopter la posture d'un réviseur extrêmement rigoureux (le fameux "Reviewer 2"). Cette sous-routine analyse le texte généré pour détecter les failles fatales qui conduisent généralement au rejet dans les conférences de premier plan : une contribution de recherche peu claire, un désalignement avec la portée de la conférence, des limitations méthodologiques telles que l'absence d'études d'ablation, ou une contextualisation insuffisante de la littérature.6 Le fichier recommendation\_system\_prompt.txt oriente ensuite l'agent vers la formulation de solutions algorithmiques ou narratives concrètes pour pallier les défauts identifiés par la critique. Enfin, le tuning\_system\_prompt.txt se concentre sur l'excellence de la syntaxe LaTeX et la stricte conformité aux directives typographiques de la publication cible.9

L'utilisation de structures JSON formalisées dans le dossier schemas/ est une garantie contre la dérive narrative inhérente aux grands modèles de langage. Des schémas tels que critic\_output.schema.json obligent l'agent à structurer son analyse critique selon des vecteurs d'évaluation prédéfinis : nouveauté, validité technique, clarté, reproductibilité et impact.8 Le dossier assets/examples/ vient compléter cette contrainte par le biais d'un apprentissage en contexte (Few-Shot Prompting). Ces exemples dorés calibrent le ton académique de l'agent, garantissant que le vocabulaire généré évite le style "chat" générique et correspond aux standards d'une publication par des pairs.10

Les scripts Python situés dans le dossier validators/ agissent comme l'infrastructure de contrôle automatisé. Le fichier orchestrator.py gère le flux de travail de l'agent, organisant la transition séquentielle du texte brut de la phase de rédaction à l'évaluation par le critique, puis à la phase d'implémentation des recommandations.12 Le script validate\_outputs.py s'assure de l'intégrité technique du livrable final. Il vérifie par exemple que le code LaTeX généré se compile sans erreur et que les limites strictes de pages ou de mots imposées par les conférences ou les journaux cibles ne sont pas violées.13

## **Modélisation Narrative selon l'Archétype Académique**

Pour configurer ce Skill avec une précision chirurgicale, il est impératif d'encoder les structures narratives issues des meilleures publications récentes, en particulier celles primées lors d'éditions comme NeurIPS 2025\. L'agent doit être capable d'identifier le paradigme de recherche requis (Empirique, Théorique ou Benchmark) et d'appliquer la macro-structure narrative correspondante avec une fidélité absolue.14

### **Le Standard Empirique et Architectural**

Dans les conférences en intelligence artificielle, les articles empiriques à grande échelle requièrent une structure qui démontre une investigation systématique, une échelle computationnelle massive et une ablation rigoureuse des composants architecturaux.14 L'analyse du document de référence "Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free" établit les normes narratives et structurelles que l'agent doit reproduire pour ce type de manuscrit.14

Le récit d'un tel article doit suivre une progression logique de type "Problème-Solution-Mécanisme". L'introduction générée par l'agent ne doit pas se contenter de dresser un historique exhaustif et verbeux d'une méthode. Au contraire, elle doit aller droit au but, identifier une faille précise dans la littérature existante et formuler la contribution clé en une ou deux phrases dès le premier paragraphe.14 Dans le papier de référence, cette dynamique est illustrée par l'affirmation que les mécanismes de "gating", bien que largement utilisés depuis les réseaux LSTM et Highway, ont des effets spécifiques qui restent insuffisamment explorés de manière isolée.14 L'agent doit structurer le récit de manière à démêler ces facteurs architecturaux confondus.

Les meilleurs articles empiriques utilisent invariablement une figure de synthèse percutante dès la première page, et l'agent doit concevoir la structure LaTeX correspondante (souvent via un environnement \\begin{figure\*} pour couvrir les deux colonnes) pour intégrer cette visualisation.14 Cette figure doit capturer visuellement l'architecture proposée, les positions étudiées (par exemple, les portes ![][image1] à ![][image2]), ainsi que des graphiques prouvant les gains de performance (comme la baisse de la perplexité, l'augmentation des scores MMLU) et les courbes démontrant la stabilité de l'entraînement ou l'atténuation des pics de perte.14

L'agent doit ensuite structurer la section expérimentale pour démontrer une robustesse absolue. Il doit organiser la présentation de comparaisons exhaustives, s'inspirant du modèle de référence qui déploie 30 variantes de modèles MoE (Mixture of Experts) de 15 milliards de paramètres et des modèles denses de 1,7 milliard de paramètres, entraînés sur un corpus massif de 3,5 billions de tokens.14 L'agent est instruit pour formater des tableaux organisés (\\begin{table}) comparant ces modèles contre des baselines naïves et à l'état de l'art, en isolant méthodiquement chaque variable.14 Une fois les résultats empiriques établis, le flux narratif imposé par l'agent doit se diriger vers une analyse thématique approfondie expliquant les mécanismes sous-jacents, tels que la manière dont la modification architecturale introduit une non-linéarité bénéfique ou induit une sparsité dépendante de la requête capable d'éliminer les phénomènes de "attention sinks".14

### **Le Standard Théorique et Mathématique**

La rédaction d'un article théorique exige une fluidité narrative différente, conçue pour rendre des démonstrations mathématiques extrêmement denses accessibles et convaincantes pour la communauté des pairs.14 En s'appuyant sur l'architecture du document "Optimal Mistake Bounds for Transductive Online Learning", les directives de l'agent pour le domaine théorique se concentrent sur la clarté conceptuelle préalable à la rigueur formelle.14

L'abstract rédigé par l'agent doit immédiatement frapper par l'importance de la résolution, par exemple en annonçant la clôture d'un problème ouvert depuis des décennies.14 Il doit quantifier précisément l'amélioration théorique apportée, en utilisant la terminologie asymptotique adéquate pour décrire, par exemple, une "amélioration exponentielle" ou un "écart quadratique" entre une ancienne borne de ![][image3] et une nouvelle borne de ![][image4].14 Le cadre de référence mathématique, comme la dimension de Littlestone (![][image5]), doit être introduit avec une grande précision notationnelle.14

Une norme structurelle cruciale pour les articles théoriques de niveau A\* est l'inclusion d'un "Aperçu Technique" (Technical Overview), généralement placé en Section 2\. Le Skill doit être programmé pour générer cette section avant de plonger dans les preuves formelles.14 L'agent y développe l'intuition du lecteur en décomposant les heuristiques et la logique stratégique des preuves (par exemple, en expliquant de manière conceptuelle des algorithmes tels que la "minimisation de la zone de danger", la "séparation des experts" ou les "encodages creux").14 Cette section doit explicitement fournir une intuition justifiant l'émergence de la quantité mathématique centrale, rendant le développement ultérieur beaucoup plus digeste.14

Concernant la structuration des démonstrations, l'agent a l'interdiction de générer des blocs de preuves monolithiques.14 Le format standard imposé par le Skill exige une séparation stricte à l'aide des environnements LaTeX appropriés (\\newtheorem, \\begin{proof}). La séquence générée doit toujours être : premièrement, l'énoncé clair du théorème ; deuxièmement, une analyse ou une déconstruction de la stratégie (comme l'analyse des mouvements d'un adversaire rigide) ; et troisièmement, la preuve formelle détaillée, qui peut parfois être reléguée en annexe pour préserver la fluidité du texte principal.14 Par ailleurs, l'agent doit encadrer les problèmes d'apprentissage comme des jeux à somme nulle en information parfaite, utilisant des listes structurées pour délimiter les tours et les capacités des acteurs, soulignant par exemple la différence entre un adversaire adaptatif et un adversaire transductif.14

### **Le Standard des Ensembles de Données et Benchmarks**

Les publications introduisant de nouveaux ensembles de données (Datasets) ou des bancs d'essai (Benchmarks) obéissent à des règles d'évaluation très spécifiques, centrées sur la taille de l'échantillon, la diversité et la rigueur de la méthodologie d'annotation humaine.14 Le document "Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)", primé dans la catégorie Datasets de NeurIPS, sert de modèle de base.14

Pour ce type d'article, l'agent ne doit pas se contenter de présenter des listes de données ; il doit générer un cadre conceptuel. Le Skill est instruit pour structurer des taxonomies hiérarchiques complètes décrivant la nature des données. Dans le modèle de référence, l'agent analyserait un corpus pour générer 6 catégories de haut niveau (Génération de contenu créatif, Idéation, Scénarios spéculatifs, etc.) et 17 sous-catégories, fondées non pas sur des tâches synthétiques, mais sur des interactions naturelles extraites du monde réel.14

La méthodologie d'annotation doit souligner la densité et le pluralisme. Pour pallier les limites des évaluations automatisées stéréotypées, l'agent doit mettre en exergue des statistiques démontrant une rigueur humaine exceptionnelle. Le récit doit s'appuyer sur des chiffres massifs, tels que 31 250 annotations humaines, et surtout, insister sur la densité d'annotation, par exemple en soulignant l'utilisation de 25 annotations indépendantes par exemple de requête.14 L'agent explique dans sa narration que cette redondance extrême est nécessaire pour capturer et mesurer les préférences idiosyncrasiques individuelles face à des requêtes ouvertes, plutôt que de forcer un consensus illusoire.14

Enfin, la visualisation des données est primordiale pour prouver le phénomène étudié. L'agent doit structurer le manuscrit pour inclure et décrire des visualisations complexes de réduction de dimensionnalité. Il décrira textuellement comment des techniques telles que l'Analyse en Composantes Principales (PCA) transforment les plongements de phrases (embeddings) de centaines de réponses générées par divers modèles en un espace bidimensionnel.14 Le texte généré par l'agent articulera comment cette visualisation prouve visuellement l'effondrement modal (mode collapse), en distinguant la répétition intra-modèle de l'homogénéité inter-modèles, où des modèles structurellement différents convergent de manière troublante vers des clusters sémantiques identiques.14

## **Dichotomie Sectorielle : L'Intelligence Artificielle face à l'Économie Financière**

L'un des aspects les plus sophistiqués de cet agent IA est sa capacité à adapter drastiquement sa configuration de sortie en fonction du domaine cible. Un manuscrit parfaitement formaté pour NeurIPS serait immédiatement rejeté par le Journal of Finance ou les conférences de l'AFA/WFA, et inversement. Ces disciplines opèrent avec des traditions épistémologiques, des attentes structurelles et des directives de formatage profondément divergentes.15 L'agent doit donc agir comme un traducteur de normes académiques.

### **Comparaison des Normes et Contraintes de Soumission**

Les contraintes administratives et typographiques imposées par les comités de programme constituent le premier filtre de sélection. Le tableau suivant synthétise les règles que l'agent intègre dans sa sous-routine de validation (validate\_outputs.py) selon le domaine :

| Paramètre Structurel | Intelligence Artificielle (Ex: NeurIPS, ICML, ICLR) | Économie Financière (Ex: AFA, WFA, Journal of Finance) |
| :---- | :---- | :---- |
| **Limite de Longueur** | Longueur très stricte limitée à 9 pages pour le contenu principal. Les figures et les tableaux doivent être compressés dans cet espace.9 | Tolérance élevée, jusqu'à 60 pages, incluant les annexes internes, les références, les figures et les tableaux d'une grande densité.15 |
| **Formatage Typographique** | Imposition d'un fichier de style LaTeX dédié (ex. neurips\_2025.sty) qui régit unilatéralement les marges, les polices et l'interligne.13 | Approche plus classique : interligne de 1.5, police 12 points, marges de 1 pouce. Exige l'utilisation d'une page de titre distincte et séparée.18 |
| **Règles d'Anonymisation** | Double-aveugle extrêmement strict à la soumission. L'agent doit utiliser des options LaTeX spécifiques (omettre final) pour activer la numérotation des lignes pour les réviseurs.17 | Historiquement simple-aveugle pour les revues (les réviseurs connaissent les auteurs), avec des déclarations de conflits d'intérêts obligatoires dès la page de titre.18 |
| **Checklist et Transparence** | **Obligatoire.** Une checklist encodée dans le fichier LaTeX abordant la reproductibilité, l'éthique et la gestion des données doit être incluse sous peine de rejet direct.20 | Pas de checklist générique intégrée au LaTeX. L'accent est mis sur les politiques de partage de code post-acceptation et les lettres de motivation spécifiques.18 |
| **Codes de Classification** | Utilisation de mots-clés libres et de catégories de sous-domaines (ex. Reinforcement Learning, Vision). | **Obligatoire.** Utilisation stricte des codes de classification JEL (Journal of Economic Literature) pour indexer l'article.21 |

### **Le Cœur de l'Argumentation : Ablation Empirique versus Stratégie d'Identification Causale**

La divergence la plus profonde entre un article d'intelligence artificielle et un article d'économie financière réside dans la nature même de la preuve scientifique attendue. L'agent doit modifier radicalement sa structure argumentative en fonction du domaine.

Dans le domaine de l'IA (NeurIPS, ICML), l'agent concentre son récit sur la démonstration de l'efficacité prédictive, la nouveauté algorithmique et l'évolutivité (scalability). La charge de la preuve repose sur des évaluations empiriques exhaustives sur des bancs d'essai standardisés, comparant la méthode proposée à l'état de l'art par le biais d'expériences d'ablation minutieuses qui prouvent l'utilité de chaque composant architectural.4 L'agent construit une narration axée sur l'optimisation et les performances quantitatives.

À l'inverse, dans les recherches de premier plan en finance, l'agent doit articuler l'ensemble du manuscrit autour d'une "Stratégie d'Identification" (Identification Strategy) robuste.23 La recherche empirique en comptabilité et en finance s'appuie massivement sur des données observationnelles historiques (marchés boursiers, bilans d'entreprises) plutôt que sur des environnements contrôlés ou simulés.24 Ces données sont par nature sujettes à de graves biais de sélection et à l'endogénéité. Par conséquent, il ne suffit pas de montrer qu'une variable prédit une autre ; l'agent doit structurer le récit pour défendre rigoureusement l'affirmation causale que "A cause B".25

Pour les soumissions à l'AFA ou au Journal of Finance, le module de rédaction de l'agent est programmé pour introduire cette stratégie d'identification causale dès l'introduction, avant même d'aborder les modèles détaillés ou les résultats.15 L'agent doit générer un texte fluide expliquant comment les auteurs isolent l'effet de la variable d'intérêt des éventuels facteurs de confusion (confounding factors).23 Le récit doit justifier l'approche économétrique choisie, en expliquant pourquoi des modèles utilisant des variables instrumentales (IV), une discontinuité de régression (RDD), des expériences naturelles ou des approches en doubles différences (Difference-in-Differences) sont appropriés pour contourner les problèmes de causalité inverse ou de biais de variables omises.23 L'agent critique (critic\_system\_prompt.txt) est paramétré pour attaquer impitoyablement les brouillons sur ces aspects, sachant que les faiblesses dans l'identification causale constituent le motif de rejet le plus commun par les réviseurs en finance.28

### **Transparence Éthique et Déclarations sur l'Utilisation de l'IA**

L'évolution récente des normes académiques a introduit des exigences strictes concernant l'utilisation des LLMs dans la recherche, que l'agent lui-même doit savoir formater et inclure dans le manuscrit.

Pour NeurIPS et les conférences similaires, l'agent intègre la "Paper Checklist" obligatoire directement dans le flux LaTeX. Cette checklist exige des auteurs qu'ils attestent de la reproductibilité des expériences, déclarent si des scripts sont fournis pour reproduire les résultats principaux, détaillent les ressources de calcul utilisées et justifient l'impact sociétal plus large de la recherche.20 L'agent doit s'assurer que des justifications textuelles sont insérées si certaines réponses sont négatives. De plus, la politique de NeurIPS exige que si un LLM a été utilisé comme un composant original de l'approche ou de l'expérience, cela doit être documenté, bien que l'utilisation de l'IA pour la simple correction grammaticale ou l'édition ne nécessite pas de divulgation formelle.32

Dans les revues de finance comme le Journal of Finance, les règles de divulgation sont devenues très explicites. Les auteurs restent seuls responsables des textes générés ou corrigés par l'IA et doivent vérifier chaque résultat.18 Plus important encore, si l'IA a été utilisée pour créer de nouveaux ensembles de données, classifier des informations ou analyser des textes (par exemple, analyser le sentiment des rapports financiers), l'agent doit générer une section méthodologique qui documente le modèle spécifique utilisé (avec horodatage de la version, comme "OpenAI model gpt-4.1-2025-10-01") et fournit la documentation détaillée des prompts employés pour garantir la reproductibilité.18 L'agent insérera ces divulgations dans les sections méthodologiques ou les notes de bas de page appropriées, en se conformant aux directives stipulant que l'IA ne peut en aucun cas être listée comme co-auteur.18

## **Ingénierie Typographique et Bonnes Pratiques LaTeX**

Pour qu'un article soit perçu comme un travail de niveau A\*, la perfection sémantique doit s'accompagner d'une perfection syntaxique absolue. Un code LaTeX mal structuré, générant des tableaux illisibles ou des erreurs de compilation, trahit un manque de rigueur professionnelle. Le module de l'agent dirigé par le tuning\_system\_prompt.txt est spécifiquement conçu pour imposer des pratiques d'ingénierie typographique qui différencient un manuscrit professionnel d'un brouillon amateur.35

### **Les Packages Indispensables au Formatage Professionnel**

L'agent est instruit pour ignorer les structures LaTeX obsolètes et forcer l'inclusion et la configuration optimale d'un ensemble de packages modernes et robustes :

* **L'excellence des tableaux avec booktabs :** L'agent a l'interdiction formelle de générer des tableaux contenant des lignes verticales (|c|c|) ou des doubles lignes horizontales, qui sont considérés comme des erreurs typographiques majeures en édition scientifique.36 Au lieu de cela, l'agent utilise exclusivement le package booktabs pour générer les commandes \\toprule, \\midrule, et \\bottomrule, créant ainsi des tableaux aérés, propres et de qualité publication.37  
* **La justification optique avec microtype :** Pour maximiser la densité d'information—une nécessité absolue pour respecter la limite impitoyable de 9 pages des conférences comme NeurIPS—l'agent incorpore le package microtype.35 Ce package effectue des ajustements subtils d'espacement des polices et de protubérance des marges (kerning et hyphenation). Le système l'utilise de manière silencieuse pour réduire considérablement les avertissements de type "Overfull \\hbox" et empêcher l'apparition de lignes veuves ou orphelines, garantissant un bloc de texte d'une esthétique irréprochable.35  
* **Les références croisées intelligentes avec cleveref :** Au lieu de coder en dur des expressions telles que "Figure 1" ou "Équation (2)" qui risquent de se désynchroniser lors des révisions, l'agent déploie le package cleveref.37 L'utilisation systématique des commandes \\cref{} et \\Cref{} permet au compilateur LaTeX de déterminer automatiquement le type d'objet référencé et de le formater selon la convention linguistique et stylistique du document, assurant une cohérence absolue tout au long du manuscrit.37  
* **L'alignement numérique avec siunitx :** Les tableaux de résultats empiriques en IA ou les immenses tableaux de régression en finance nécessitent une présentation numérique impeccable. L'agent utilise le package siunitx pour garantir que les valeurs numériques, en particulier les points décimaux, sont parfaitement alignés verticalement dans les colonnes des tableaux, ce qui facilite grandement la lecture comparative des statistiques.35

### **Conventions Typographiques Spécifiques à la Finance**

Les exigences typographiques des revues économiques et financières imposent des contraintes supplémentaires que l'agent intègre lorsqu'il cible ces publications.42 Les tableaux complexes contenant de multiples modèles de régression doivent être subdivisés logiquement. L'agent utilise la convention standard des panels ("Panel A", "Panel B", etc.) pour segmenter verticalement les grands tableaux sans avoir à répéter les en-têtes de colonnes ou les légendes.21

De plus, lors du formatage des résultats d'estimation, l'agent veille à ce que les erreurs standard (standard errors) soient rapportées systématiquement entre parenthèses sous les coefficients correspondants.21 Bien que certaines directives générales demandent d'éviter les astérisques pour noter la significativité 42, l'agent s'adapte à la pratique empirique dominante du journal cible, plaçant généralement les valeurs avec un zéro initial devant le point décimal (ex. 0.357, et non.357).21 L'agent est également programmé pour éviter l'utilisation de la commande \\textbf pour mettre en évidence du texte dans les paragraphes, privilégiant systématiquement \\emph pour souligner un point avec élégance.39

## **Le Workflow Opérationnel de l'Orchestrateur**

La véritable innovation de ce système ne réside pas uniquement dans sa base de connaissances, mais dans son script d'orchestration (validators/orchestrator.py). Plutôt que d'ordonner au modèle de langage de rédiger l'intégralité d'un article en une seule itération monolithique—ce qui entraînerait inévitablement une perte de contexte, des hallucinations et une structure diluée—l'orchestrateur impose un flux de travail séquentiel, collaboratif et itératif, simulant le processus de rédaction d'une équipe de recherche humaine expérimentée.3

### **De l'Idéation à la Génération du Brouillon**

Le processus débute par une phase de définition rigoureuse. Avant de générer la moindre ligne de code LaTeX, l'agent exige l'établissement de la contribution centrale de la recherche.3 L'orchestrateur évalue le dépôt de code, les résultats expérimentaux et les documents d'entrée fournis par l'utilisateur. L'objectif est de formuler cette contribution en une seule phrase claire et indubitable. Si le système détecte une ambiguïté majeure ou de multiples cadrages contradictoires, son niveau de confiance chute ("Low confidence"). L'agent suspend alors le processus de rédaction autonome pour poser une à deux questions de clarification très ciblées à l'utilisateur, refusant d'avancer sur des bases instables.3

Une fois la contribution validée, le processus de rédaction proactive s'enclenche ("High" ou "Medium confidence").3 L'agent génère le manuscrit section par section, en signalant explicitement les hypothèses ou les incertitudes dans le brouillon pour solliciter l'approbation du chercheur (par exemple, en insérant une note "Framed contribution as X — adjust if needed").3 La rédaction suit des heuristiques de haut niveau : l'abstract est construit selon une formule dense de 5 phrases ; l'introduction est strictement limitée à 1 ou 1,5 pages pour éviter les digressions historiques inutiles ; et la section des travaux connexes est organisée méthodologiquement par concepts ou stratégies, plutôt que par une énumération ennuyeuse d'articles individuels.4

### **La Boucle de Réfutation (Rebuttal) et de Validation**

Le cycle de vie d'un manuscrit ne s'arrête pas à la soumission. L'agent intègre également des compétences avancées pour gérer la phase de réfutation (Rebuttal) face aux critiques des réviseurs. L'orchestrateur analyse les rapports d'évaluation et prépare une réponse structurée en suivant une tactique précise : remercier sincèrement les réviseurs pour leurs commentaires positifs (afin d'établir un ton constructif), aborder immédiatement et en priorité les préoccupations les plus graves ou les failles identifiées, puis traiter les questions mineures ou les coquilles.44

Lors de la rédaction de la réfutation, l'agent est programmé pour être extrêmement spécifique.44 Au lieu de formuler des promesses vagues (ex. "Nous ajouterons ces statistiques dans la révision"), l'agent génère directement le résultat demandé ou le paragraphe exact qui sera inséré dans le document final (ex. "La valeur de la déviation standard est de 8.2 ; ce texte a été ajouté à la section Discussion").44 Cette spécificité rassure les directeurs de programme (Area Chairs) sur le fait que les modifications sont réalistes et ne dénatureront pas l'article de manière inattendue.44

Enfin, le script de validation (validate\_outputs.py) compile le code LaTeX en arrière-plan. S'il détecte des erreurs de compilation, comme un symbole esperluette (&) manquant dans un tableau généré avec booktabs, l'erreur est interceptée, analysée, et renvoyée au LLM via le tuning\_system\_prompt.txt pour une correction chirurgicale automatisée. Ce processus itératif garantit que le document final livré au chercheur n'est pas seulement sémantiquement brillant, mais techniquement prêt à être soumis aux plateformes d'évaluation exigeantes comme OpenReview.5

En définitive, la conception de cette architecture d'agent IA transcende la simple maîtrise de la génération de langage naturel. Elle matérialise une compréhension profonde des normes épistémologiques et des cadres narratifs spécifiques à l'IA empirique, à la théorie mathématique et à l'économie financière. En orchestrant ces règles au sein d'une structure modulaire validée par des schémas stricts, l'agent garantit une production académique dont le niveau de rigueur et le formatage sont indiscernables de l'état de l'art mondial.

#### **Sources des citations**

1. Agent Skills :Standard for Smarter AI | by Plaban Nayak \- Medium, consulté le mai 12, 2026, [https://nayakpplaban.medium.com/agent-skills-standard-for-smarter-ai-bde76ea61c13](https://nayakpplaban.medium.com/agent-skills-standard-for-smarter-ai-bde76ea61c13)  
2. Agent Skills \- Claude API Docs, consulté le mai 12, 2026, [https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)  
3. Research Paper Writing — Write ML papers for NeurIPS/ICML/ICLR: design→submit, consulté le mai 12, 2026, [https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/research/research-research-paper-writing](https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/research/research-research-paper-writing)  
4. ml-paper-writing — AI agent skill | explainx.ai, consulté le mai 12, 2026, [https://explainx.ai/skills/davila7/claude-code-templates/ml-paper-writing](https://explainx.ai/skills/davila7/claude-code-templates/ml-paper-writing)  
5. ml-paper-writing | Skills Marketplace \- LobeHub, consulté le mai 12, 2026, [https://lobehub.com/zh/skills/galaxy-dawn-claude-scholar-ml-paper-writing](https://lobehub.com/zh/skills/galaxy-dawn-claude-scholar-ml-paper-writing)  
6. Why AI Research Papers Get Rejected (And How to Fix It Before Submission), consulté le mai 12, 2026, [https://jngr5.com/jngr/why\_ai\_research\_papers\_get\_rejected/](https://jngr5.com/jngr/why_ai_research_papers_get_rejected/)  
7. As a reviewer for a conference, what are the most common reasons you reject research papers? \- Quora, consulté le mai 12, 2026, [https://www.quora.com/As-a-reviewer-for-a-conference-what-are-the-most-common-reasons-you-reject-research-papers](https://www.quora.com/As-a-reviewer-for-a-conference-what-are-the-most-common-reasons-you-reject-research-papers)  
8. Paper Writing Best Practices \- ICML 2026, consulté le mai 12, 2026, [https://icml.cc/Conferences/2022/BestPractices](https://icml.cc/Conferences/2022/BestPractices)  
9. 2025 Reviewer Guidelines \- NeurIPS 2026, consulté le mai 12, 2026, [https://neurips.cc/Conferences/2025/ReviewerGuidelines](https://neurips.cc/Conferences/2025/ReviewerGuidelines)  
10. Comparative analysis of text readability and writing styles in AI-generated vs. Human-written academic abstracts \- PMC, consulté le mai 12, 2026, [https://pmc.ncbi.nlm.nih.gov/articles/PMC13061212/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061212/)  
11. Just realized… what's the real diff between human writing and AI writing? \- Reddit, consulté le mai 12, 2026, [https://www.reddit.com/r/WritingWithAI/comments/1mvinuv/just\_realized\_whats\_the\_real\_diff\_between\_human/](https://www.reddit.com/r/WritingWithAI/comments/1mvinuv/just_realized_whats_the_real_diff_between_human/)  
12. Building Effective AI Agents: Architecture Patterns and Implementation Frameworks | Anthropic, consulté le mai 12, 2026, [https://resources.anthropic.com/hubfs/Building%20Effective%20AI%20Agents-%20Architecture%20Patterns%20and%20Implementation%20Frameworks.pdf](https://resources.anthropic.com/hubfs/Building%20Effective%20AI%20Agents-%20Architecture%20Patterns%20and%20Implementation%20Frameworks.pdf)  
13. NeurIPS 2025 Call for Papers, consulté le mai 12, 2026, [https://neurips.cc/Conferences/2025/CallForPapers](https://neurips.cc/Conferences/2025/CallForPapers)  
14. 2510.22954v1.pdf  
15. Journal of Finance Submission Guide (2026) \- Manusights, consulté le mai 12, 2026, [https://manusights.com/blog/journal-of-finance-submission-guide](https://manusights.com/blog/journal-of-finance-submission-guide)  
16. Trade-offs in Financial AI: Explainability in a Trilemma with Accuracy and Compliance \- arXiv, consulté le mai 12, 2026, [https://arxiv.org/html/2602.01368v1](https://arxiv.org/html/2602.01368v1)  
17. Formatting Instructions For NeurIPS 2025 \- arXiv, consulté le mai 12, 2026, [https://arxiv.org/html/2506.15953v1](https://arxiv.org/html/2506.15953v1)  
18. Submission to the Journal of Finance, consulté le mai 12, 2026, [https://afajof.org/submissions/](https://afajof.org/submissions/)  
19. JFI\&P Submission Guidelines and Requirements \- The American Finance Association, consulté le mai 12, 2026, [https://afajof.org/jfip-submissions/](https://afajof.org/jfip-submissions/)  
20. NeurIPS Paper Checklist Guidelines, consulté le mai 12, 2026, [https://neurips.cc/public/guides/PaperChecklist](https://neurips.cc/public/guides/PaperChecklist)  
21. JEL Style Guide \- American Economic Association, consulté le mai 12, 2026, [https://www.aeaweb.org/journals/jel/style-guide](https://www.aeaweb.org/journals/jel/style-guide)  
22. JEL Classification Codes Guide \- American Economic Association, consulté le mai 12, 2026, [https://www.aeaweb.org/jel/guide/jel.php](https://www.aeaweb.org/jel/guide/jel.php)  
23. Writing Tips for Crafting Effective Economics Research Papers – 2023-2024 Edition \- IZA@LISER Network, consulté le mai 12, 2026, [https://docs.iza.org/dp16276.pdf](https://docs.iza.org/dp16276.pdf)  
24. Causal Inference in Accounting Research1 \- CDN, consulté le mai 12, 2026, [https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2017/07/Gow2015-1dh94vb.pdf](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2017/07/Gow2015-1dh94vb.pdf)  
25. Writing Tips for Ph. D. Students \- Rice Economics, consulté le mai 12, 2026, [https://economics.rice.edu/sites/g/files/bxs4046/files/inline-files/Cochrane%202005%20Writing%20Tips.pdf](https://economics.rice.edu/sites/g/files/bxs4046/files/inline-files/Cochrane%202005%20Writing%20Tips.pdf)  
26. How to discuss the empirical strategy and the identification of a paper : r/academiceconomics \- Reddit, consulté le mai 12, 2026, [https://www.reddit.com/r/academiceconomics/comments/17mywh7/how\_to\_discuss\_the\_empirical\_strategy\_and\_the/](https://www.reddit.com/r/academiceconomics/comments/17mywh7/how_to_discuss_the_empirical_strategy_and_the/)  
27. Causal inference and omitted variable bias in financial aid research: Assessing solutions, consulté le mai 12, 2026, [https://www.researchgate.net/publication/228857191\_Causal\_inference\_and\_omitted\_variable\_bias\_in\_financial\_aid\_research\_Assessing\_solutions](https://www.researchgate.net/publication/228857191_Causal_inference_and_omitted_variable_bias_in_financial_aid_research_Assessing_solutions)  
28. Causal Inference in Accounting Research \- Article \- Faculty & Research, consulté le mai 12, 2026, [https://www.hbs.edu/faculty/Pages/item.aspx?num=50473](https://www.hbs.edu/faculty/Pages/item.aspx?num=50473)  
29. Shock-Based Causal Inference in Corporate Finance Research, consulté le mai 12, 2026, [https://www.ecgi.global/sites/default/files/working\_papers/documents/SSRN-id1718555.pdf](https://www.ecgi.global/sites/default/files/working_papers/documents/SSRN-id1718555.pdf)  
30. Identification Is Not Causality, and Vice Versa | The Review of Corporate Finance Studies | Oxford Academic, consulté le mai 12, 2026, [https://academic.oup.com/rcfs/article/7/1/1/4590088](https://academic.oup.com/rcfs/article/7/1/1/4590088)  
31. Formatting Instructions For NeurIPS 2025 \- arXiv, consulté le mai 12, 2026, [https://arxiv.org/html/2502.07599v2](https://arxiv.org/html/2502.07599v2)  
32. NeurIPS 2025 Policy on the Use of Large Language Models, consulté le mai 12, 2026, [https://neurips.cc/Conferences/2025/LLM](https://neurips.cc/Conferences/2025/LLM)  
33. Editorial Policies \- The American Finance Association, consulté le mai 12, 2026, [https://afajof.org/editorial-policies/](https://afajof.org/editorial-policies/)  
34. Journal of Financial and Quantitative Analysis \- Cambridge University Press & Assessment, consulté le mai 12, 2026, [https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/information/author-instructions/preparing-your-materials](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/information/author-instructions/preparing-your-materials)  
35. Thesis Writing in LaTeX. A Practical, Example-Driven Guide | by Ivan Ocampo | Medium, consulté le mai 12, 2026, [https://ivan-ocampo.medium.com/thesis-writing-in-latex-3e0d587f3b5d](https://ivan-ocampo.medium.com/thesis-writing-in-latex-3e0d587f3b5d)  
36. LaTeX Best Practices: Lessons Learned from Writing a PhD Thesis | semipol.de, consulté le mai 12, 2026, [https://www.semipol.de/posts/2018/06/latex-best-practices-lessons-learned-from-writing-a-phd-thesis/](https://www.semipol.de/posts/2018/06/latex-best-practices-lessons-learned-from-writing-a-phd-thesis/)  
37. Professional paper writing in Latex \[2016\] | Marco De Nadai, consulté le mai 12, 2026, [https://www.marcodena.it/post/professional-paper-writing-in-latex-2016/](https://www.marcodena.it/post/professional-paper-writing-in-latex-2016/)  
38. LaTeX tips, advice and best practices for scientific writing \- GitHub, consulté le mai 12, 2026, [https://github.com/thbtppl/latex-tips-advice](https://github.com/thbtppl/latex-tips-advice)  
39. Academic Writing in LaTeX: Best and Worst Practices \- GitHub Pages, consulté le mai 12, 2026, [https://yegor256.github.io/latex-best-practices/main.pdf](https://yegor256.github.io/latex-best-practices/main.pdf)  
40. The cleveref package, consulté le mai 12, 2026, [https://ctan.math.illinois.edu/macros/latex/contrib/cleveref/cleveref.pdf](https://ctan.math.illinois.edu/macros/latex/contrib/cleveref/cleveref.pdf)  
41. Best practices and general guidance : r/LaTeX \- Reddit, consulté le mai 12, 2026, [https://www.reddit.com/r/LaTeX/comments/zr1qms/best\_practices\_and\_general\_guidance/](https://www.reddit.com/r/LaTeX/comments/zr1qms/best_practices_and_general_guidance/)  
42. AEA Papers and Proceedings Style Guide \- American Economic Association, consulté le mai 12, 2026, [https://www.aeaweb.org/journals/pandp/style-guide](https://www.aeaweb.org/journals/pandp/style-guide)  
43. How To Write a Scientific Paper and Format it Using LATEX \- Harvard University, consulté le mai 12, 2026, [https://hoffman.physics.harvard.edu/Hoffman-Example-Paper.pdf](https://hoffman.physics.harvard.edu/Hoffman-Example-Paper.pdf)  
44. My Rebuttal-Writing Process for HCI Venues, consulté le mai 12, 2026, [https://cs.stanford.edu/\~merrie/merrie\_rebuttal\_tips.pdf](https://cs.stanford.edu/~merrie/merrie_rebuttal_tips.pdf)  
45. How we write rebuttals \- Devi Parikh, consulté le mai 12, 2026, [https://deviparikh.medium.com/how-we-write-rebuttals-dc84742fece1](https://deviparikh.medium.com/how-we-write-rebuttals-dc84742fece1)  
46. paper submission \- How should I write rebuttal? \- Academia Stack Exchange, consulté le mai 12, 2026, [https://academia.stackexchange.com/questions/176216/how-should-i-write-rebuttal](https://academia.stackexchange.com/questions/176216/how-should-i-write-rebuttal)  
47. Rebuttal How-to: Strategies, Tactics, and the Big Picture in Research \- People, consulté le mai 12, 2026, [https://people.cs.vt.edu/\~danfeng/papers/Yao-Rebuttal-Howto.pdf](https://people.cs.vt.edu/~danfeng/papers/Yao-Rebuttal-Howto.pdf)

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABcAAAAYCAYAAAARfGZ1AAABFElEQVR4Xu2RvWoCURCFh6RIEWzSBiwCKX0AbRLQTiFgk4cQQWzEKqRVIqmE1GnzChaWthYWpkpl4Q8hlip6hnuvLmd115UllR98KHOc4ywrcuYEbmEFfsA7zzzj+R6ZT7iG3zAP72EbjmDaZiehiwt4zQGoi8n7HBzDUsKv0rzIwzB+xSxeckCE/bmPlJilHw72ELl8JWYpwUEcaHHki44lqPwJZuEDfIQ58b+XAmzQbIsWj3loKcEX2R1Qgxc2u4FV2JOQ8kOXOzQf8tDSlYDygZjlKw4sZTH5MweWwHLFXe8e2ZH0ZIfQ8iYPmY7simb289VmX+5He9DyNx7GhZa3eBgXWv7Owzj4g1M4gXPKzvwzG481QQWvvMJ1AAAAAElFTkSuQmCC>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABcAAAAYCAYAAAARfGZ1AAABJUlEQVR4XmNgGAVkAGkgLgDimUCshCRuhcQmGSwG4v9AfBuIvYFYFYinAfFzILaEypEFQBp/AzE3ugQQVDJA5C+hSxAD/jAQdhVIPghdkBD4wADRyIwugQYIWY4BdBkgmh6iS2ABJBv+lwGiiRddghoAZDDJLiIW4DPcH4idgdgeiB2A2IUBNV6eAXETEM8G4p9I4nAAMvg1uiAUZANxPQPCAeVAzIQk/4sBknSnI4mhAHwuhwGQ/C10QSAIQxdAB9cYIJrZ0SWgIJcBIh+OLsEAMXw1AyRX4wQw1yN7GQTkkOSwAWRDcakBg70MCIPeQelGqNwamCI8AKQeVA5RBRwB4lNIfJDhJkh8isBKBtSMhzdYyAFvgXgREP8DYjE0uVFAZwAAegZEK5nCnUgAAAAASUVORK5CYII=>

[image3]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEMAAAAYCAYAAAChg0BHAAADO0lEQVR4Xu2XS6hNYRTHl2chiuQROZh4homBqJs8krxHShRi4FEmJgaUgZQyMVIKKQaMSELJIxRJSl4Tybu832/W/35r3bvO2muf23k49w7Or/7dvf7r2/t+e+3vdYgaNKgH07zRwZjtjbboxtrA2sOaw+pcnM7lC6uT80a6uD1A/0fJdXfWe5PLpRfrG+sja6B4k1jPWT9Y/cSLuMhqMvFr1l9Re/KWsv1YzLph4gw9Kd2AQkTcppQf7RPMCIpfehjFfr15Sdl+INYPnuETpQYFnzD4CiuoPqrtGUBx+3qDPpx23mrWV+e1kPeiFm3TJfAjMK3ycvUEfZjqTSrRt3KK0d94q8SL6Ev5uZWsp6yDlEZQxFjWPtZWiXdSet7klhYxWLSPsBay1lF+H+DP9SYopxiWa5ReKiIqBlZzeNilFAxX7FyWh6wHcj2F0j3YEa6yDmujAEx3FBgcorjPCjYFP32aOUbppnk+IfShlMfOYvnDuuQ8JSrGT9Zd53Wl1G6wxDMltiD+5TwPng1ZcN855yn3WI+8qeDGvCSqjTw6boGnX8Lji9FDYgxfD/z7cr1eYkupLwxmUMrreUKB1+Q85RSVeOYmyk/CP+5NSv4Bbwq+GCsknmU8xb4sDm64nt+abo53mdjzm7J9XxN4lpMU5Ceyxsk1HlowOUVvwmluufFxSLtgYosvBg5wiLF4emwxNMa0+CDXu00uwt8PngSeBdP1jTfBfvk7nnXUJigN241yjd1jjMndYj02sQWHGnTGHtERnzCxAn+LiTGfywH3nw08nIz12oMPecabQCsLYXRYzosfVX9t4CkoGnJ2K14gXm/jXaHsAQht7rAuU5rbe1kTiloUg5ey/dBRgY9YoLQEeJBf5E1gXxY7hAXDKa8YIPK+s55RGjUvKP1WUYayXlHr87abnGLzVu9sI8d1Sm0+U1qsl0iM43hE1O+qwUOjRbFSsP9v8yalX9P4X0N8ogKWUvaYUBOwMPrRVA14YZw1IpDDybRa8JxB3qwVmBIoSi3AIo7ObjbecEor/03jVcp0Suvgf8UvvNWCcwaO1NgldlD2B2Il4GiANaUuoOodmWXeaNCgbf4BiE3vtaUsRYUAAAAASUVORK5CYII=>

[image4]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADcAAAAYCAYAAABeIWWlAAACb0lEQVR4XuWXu2sVQRTGj69CBQsVrCRo4xO0UhRDrqJiYeOjEiwUFXzif+CWNkKIvdFGC62shRu1sxMEW0VUrCyUEAUf52POkHO/nLnMmlxN8Acfd/d3ZjYzO7mze0XmH43mV2UWHAty0DU0LOYT+1i05E9W7TiLfizTXNHc1hzRLO4tF5nULGLZgsZSwxrNFjs+obnjaiErNVOaL5p15nZqPmq+a1abi3imGWHZkppVuyDTm8lj519oTrnzHlZI6oCJRbySVN/MBWWD1A2sH42lFvy93YEL+SqpOMQFR2n7/aw5xrIl0XVLXJS4/RtJX6UZlAbuyW2WBH42NJZaPkn8N49K7FtNbq1zZ83Nhpr+NzSjdoz2T1zNE16rzeQ8+CK/J8dwH6Zh4Tgoqf9ySRtaHsOwb+RAbQ/LR1bA0kasklTHzun5qXlOLtPRdCW+KZmSB1sl1fGZGTNXArUzLAEKb1ka9yTVl5KHQy2iY5/9JtewcET98F/CzoPaTZbgupQ7wvvnSgb+LssAtOsGrkR+ND0gDzdBzoP6LS92aLbZ8Q+JHwd5IHhbOe08HvpP3XmJaBUaOvfkh/Um8nD7yXlQv8Zy3D63ax76gnJZc9WOsTvm1x7wUvPOnZfoSO/q8USZkzKzzTnnzms2uloG9b2RzMHqeSbMR3c/3+EafP/G+RJou96O8Wbk++N1MCIcix88dkDPa1eLOkcuoiPla0QMyXT7/Obxzc535UaOw1J/7WpwwUMsC7SZXFuwCPnrM2fglwOvdokuizlkUDdNPkia5L8Cr2P47TkweCP6WxzQ3Gc5CPo9gwbFJRb/Bb8BwtS6TPjJoVcAAAAASUVORK5CYII=>

[image5]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAoAAAAYCAYAAADDLGwtAAAAm0lEQVR4XmNgGNRAAohl0AWRwUIg/g/FRWhyGECTAaKQBV0CHaxkgCgkCECKvqILwkAPEDdB2SCFNUhyYFAJxL+gbFUGhEfY4SqAIBUqyIEkdgkqhgJAAs+xiH1HFvCACqYjC0LFGpAFlkEFkYEKVAzZKQxToILIYAmS2FKYIDeSIAgEQ/kwMRRDnKECIJwNFfsH5QvBFI0CnAAAenEoOjLVGH8AAAAASUVORK5CYII=>