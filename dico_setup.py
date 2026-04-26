#!/usr/bin/env python3
import random

# 1. TA LISTE D'ÉMOJIS (Source fixe pour le tirage aléatoire)
emojis_bruts = [
    "🦑", "🎲", "🧩", "🦆", "🪙", "🪞", "🪧", "🪱", "🪭", "🪐", "🦴", "🪝", "🪔", "🪡", "🪟",
    "🪦", "🪫", "🪮", "🧲", "🪜", "🪠", "🪣", "🪢", "🪤", "🪨", "🪬", "🍄", "🌰", "🍁", "🍂",
    "🌱", "🌿", "🍃", "🪴", "🌵", "🌲", "🌳", "🍀", "🌼", "🌹", "🌺", "🌻", "🌷", "🌸",
    "🌾", "🍋", "🍊", "🍇", "🍓", "🍒", "🍑", "🥭", "🎪", "🎭", "🎨", "🎬", "🎤", "🎧",
    "🎮", "🎯", "🎳", "🎰", "🎺", "🎸", "🎹", "🎻", "🥁", "🪘", "🎼", "🎵", "🎶", "🎷",
    "🦁", "🐯", "🐻", "🐼", "🐨", "🐶", "🐱", "🐭", "🐹", "🐰", "🦊", "🦝", "🦅", "🦉",
    "🦜", "🦚", "🦩", "🕊️", "🦢", "🦗", "🐝", "🐛", "🦟", "🐌", "🐞", "🐜", "🐪", "🐫",
    "🦒", "🦓", "🔥", "💥", "✨", "🎀", "🎁", "🎂", "🎃", "🎄", "🎅", "🎆", "🎇", "🎈",
    "🎉", "🎊", "🎋", "🎌", "🎍", "🎎", "🎏", "🎐", "🎑", "🎒", "🎓", "🎡", "🎢", "🎥",
    "🎦", "🎩", "🎫", "🥀", "🥂", "🥃", "🥄", "🥅", "🥇", "🥈", "🥉", "🥊", "🥋", "🥌",
    "🥍", "🍕", "🍔", "🍟", "🍗", "🍖", "🌭", "🌮", "🌯", "🥙", "🥗", "🥘", "🥜", "🥞",
    "🍤", "🍙", "🍚", "🍛", "🍜", "🍝", "🍠", "🍢", "🍣", "🍥", "🍡", "🧘", "🧛", "🧟",
    "🧞", "🧝", "🧚", "🧜", "🧕", "🧓", "🧒", "🧑", "🧥", "🧤", "🧣", "🧦", "🧧", "🧨",
    "🧪", "🧫", "🧬", "🧭", "🧮", "🧯", "🧰", "🧱", "🧳", "🧴", "🧵", "🧶", "🧷", "🧸",
    "🧹", "🧺", "🧻", "🧼", "🧽", "🧾", "🧿", "🪲", "🪳", "🪁", "🪓", "🪕", "🪗", "🪩",
    "🪆", "🪪", "🪰", "🪶", "🪵", "🪸", "🪯", "😄", "🌍", "🌎", "🌏", "🌙", "⭐", "🌟",
    "☀️", "🌈", "⛅", "🌊", "🌋", "🏔️", "🗻", "🏕️", "🏖️", "🏗️", "🏘️", "🏙️", "🏚️", "🏛️",
    "🏟️", "🏠", "🏡", "🏢", "🏣", "🏤", "🏥", "🏦", "🏧", "🏨", "🏩", "🏪", "🏫", "🏬",
    "🚀", "✈️", "🚂", "🚢", "🚗", "🚕", "🚙", "🛻", "🚌", "🚎", "🏎️", "🚓", "🚑", "🚒",
    "🛸", "🚁", "🛶", "⛵", "🚤", "🛥️", "🛳️", "⛴️", "🚀", "🛰️", "💺", "🪂", "🚡", "🚠",
]

# 2. CARACTÈRES À ASSOCIER (Garantis uniques)
caracteres_source = (
    # Lettres latines de base
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    # Lettres latines étendues
    "ÀàÁáÂâÃãÄäÅåĄąĆćČčÇçĎďĐđÈèÉéÊêËëĖėĘęĚěĞğĢģĜĝĠġĦħ"
    "ÌìÍíÎîÏïĨĩĮįĴĵĶķĹĺĻļĽľŁłŃńŅņŇňÑñÒòÓóÔôÕõÖöØøŔŕŖŗŘř"
    "ŚśŜŝŞşŠšŢţŤťŦŧÙùÚúÛûŨũŪūŬŭŮůŰűŲųŴŵŶŷŸÿŹźŻżŽž"
    # Cyrillique
    "АаБбВвГгДдЕеЁёЖжЗзИиЙйКкЛлМмНнОоПпРрСсТтУуФфХхЦцЧчШшЩщЪъЫыЬьЭэЮюЯя"
    # Chiffres et ponctuation de base
    "0123456789 .,!?;:'-()@#\n$ "
    # Ponctuation étendue
    "«»\u201c\u201d\u2018\u2019\u2039\u203a\u2026\u2013\u2014†‡•§¶"
    # Symboles mathématiques
    "+−×÷=≠<>≤≥±∞√∑∏∫∂∆∇~^%|\\/_&*[]{}°"
    # Devises / monnaies
    "€£¥₹₽₩₪₦₫₡₢₣₤₧₨₭₮₯₰₱₲₳₴₵₿"
    # Fractions et exposants courants
    "¹²³¼½¾µ¿¡"
    # Flèches
    "←→↑↓↔↕↖↗↘↙"
    # Lettres grecques minuscules
    "αβγδεζηθικλμνξοπρστυφχψω"
    # Lettres grecques majuscules
    "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"
)
caracteres = list(dict.fromkeys(list(caracteres_source)))

# 3. MÉLANGE ALÉATOIRE (L'ordre change à chaque lancement)
pool_emojis = list(emojis_bruts)
random.shuffle(pool_emojis)

# On s'assure d'avoir assez d'émojis pour couvrir tous les caractères
if len(pool_emojis) < len(caracteres):
    print(f"⚠️  Attention : {len(caracteres)} caractères mais seulement {len(pool_emojis)} émojis disponibles.")
    print(f"   Troncature à {len(pool_emojis)} caractères.")
    caracteres = caracteres[:len(pool_emojis)]

print(f"✅ {len(caracteres)} caractères associés à {len(pool_emojis)} émojis disponibles.")

# Création des paires aléatoires
selection = pool_emojis[:len(caracteres)]
dico_decode = dict(zip(selection, caracteres))
dico_encode = dict(zip(caracteres, selection))

# 4. ÉCRITURE DANS LE FICHIER (Le mode 'w' écrase l'ancien dico.py)
with open("dico.py", "w", encoding="utf-8") as f:
    f.write("#!/usr/bin/env python3\n")
    f.write("# FICHIER GÉNÉRÉ AUTOMATIQUEMENT - NOUVEL ORDRE ALÉATOIRE\n\n")

    # Dico pour décoder (Emoji -> Texte)
    f.write("dico = {\n    ")
    for i, (k, v) in enumerate(dico_decode.items()):
        f.write(f"{repr(k)}: {repr(v)}, ")
        if (i + 1) % 5 == 0: f.write("\n    ")
    f.write("\n}\n\n")

    # Dico pour encoder (Texte -> Emoji)
    f.write("dico_inverse = {\n    ")
    for i, (k, v) in enumerate(dico_encode.items()):
        f.write(f"{repr(k)}: {repr(v)}, ")
        if (i + 1) % 5 == 0: f.write("\n    ")
    f.write("\n}\n")

print(f"🔥 'dico.py' a été écrasé et recréé avec un nouvel ordre aléatoire !")
