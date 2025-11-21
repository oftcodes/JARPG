import random

mainlog = """  You are a lost prisoner who has just been barely released from top security
confinement in Jarslerovia, a land of constant fighting and peril. But this unrest
is mostly in argument, not in combat. You were convicted there by the grevious
charges of strong coversation, and severe mental revelation!
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
  These are among the most severe crimes to ever be comminted under a single name,
and they rest on yours. Of course, you were all but the one who should have recieved
the punnishment for these acts of shame. The real colprit was one of the most well
known antispeechest of the country, though he might not be all the people think he
is, and this mass frame artist can be called by the name of Sylepotherove.
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
  This brings us to the reson that you, Owdecamerove the feared, have such a present
hating for him. The Jarslerovian goverment has now left you in a wasteland of not much
value, with only a few shops and a dark woodland in the vacinity.
"""

choicelog = """  --- You have four current choices: ---
If you select '1' you will begin to play this sandbox style game of quest and peril,
And if you select '2' you will be presented with the games lore and backstories,
To select '3' would be to sign in and acsess your saved progress,
And if you were to select '4' you would be leaving the game but your progress being
saved if you are signed in."""

posslog = ["1", "2", "3", "4"]

logo = """_/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/

         _/        _/_/        _/_/_/        _/_/_/          _/_/_/
        _/      _/    _/      _/    _/      _/    _/      _/
       _/      _/_/_/_/      _/_/_/        _/_/_/        _/  _/_/
_/    _/      _/    _/      _/    _/      _/            _/    _/
 _/_/        _/    _/      _/    _/      _/              _/_/_/

_/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/ _/"""

Q_A = [
    ["When I say 'rawrl', what do you think of?", "Cats"],
    ["What is my dog's favourite food?", "The delivery man"],
    ["Which item here should come first?", "A hat"],
    ["What is carter?", "Something small"],
    ["What do some types of option number three wear?", "A hat"],
    ["What can come with ill tidings?", "The delivery man"],
    ["David Attenborough: 'The feilinus marduleng is much like common' what?", "Cats"],
    ["Josh's walking makes you laugh in a way that isn't what?", "Something small"],
    ["Bunnies can come out of what? ", "A hat"],
    ["If you are going on a diet, what do you eat? ", "Something small"],
    ["The best pet, and like lions? ", "Cats"],
    ["Newman from Seinfeld? ", "The delivery man"],
    ["Who drives the red van? ", "The delivery man"],
    ["Percipatation reqires? ", "A hat"],
    ["What do you think you can fit through your window when you think it is closed? ", "Something small"],
    ["A famous musical? ", "Cats"]
]

knowlog = [
    {"QUS": (Q_A[x])[0], "POS": ["A hat", "Something small", "Cats", "The delivery man"], "ANS": (Q_A[x])[1]}
    for x in range(12)
]

endlog = [
    "At last, the silence has broken.",
    "The final echo of steel and thought fades into the misted plains of Jarslerovia,",
    "and in its wake remains only the steady pulse of your own living will.",
    "The cell, the accusations, the long years of whisperless confinement—",
    "all of them drift now like faint motes of dust in the vast corridor of memory.",
    "",
    "Owdecamerove the Feared, the prisoner who was never guilty,",
    "stands no longer chained by decree or doubt.",
    "You have conquered the hollow voice of Sylepotherove,",
    "the antispeechist who forged his dominion from the tongues he silenced.",
    "His words—those terrible anti-words—are ended, absorbed by your awakening.",
    "The very air trembles with the return of utterance.",
    "",
    "For so long, Jarslerovia was a nation that outlawed conversation.",
    "Words were weighed like weapons; opinions were sentenced like crimes.",
    "Those who dared to think aloud were exiled to the Confine of Unheard Thought,",
    "a citadel built from the echoes of forbidden debate.",
    "You remember its walls—cold, resonant, endless.",
    "You remember the way your own ideas ricocheted until they broke apart.",
    "Yet somehow, your mind endured.",
    "",
    "Now, as the sun bleeds its light over the broken ramparts of the capital,",
    "the world seems smaller than your voice.",
    "The ground bears the tremor of the battle just passed:",
    "syllables burnt into stone, declarations etched in glass,",
    "a battlefield not of blood but of meaning itself.",
    "",
    "You stand above the ruin of the Hall of Disputation,",
    "where Sylepotherove’s final defense crumbled beneath your clarity.",
    "The people gather, uncertain whether to listen or to hide.",
    "You speak, softly at first, the first true words they have heard in a generation:",
    "",
    "Freedom is not silence. Freedom is to speak, and to be answered.",
    "",
    "A murmur ripples through the onlookers.",
    "The sound of response—forgotten music—fills the streets.",
    "",
    "From the wastelands beyond the city, winds carry the scent of pine and rain.",
    "The woodland you once wandered in exile now seems less dark,",
    "as though even the trees have found courage to rustle again.",
    "Each leaf vibrates with potential speech,",
    "and every stone hums with buried testimony.",
    "",
    "The guards who once dragged you through corridors of judgment now bow their heads.",
    "They cannot meet your eyes, for they remember your trial—",
    "the moment you were condemned not for violence, but for conversation.",
    "They remember how the courtroom fell silent when you spoke your defense,",
    "and how Sylepotherove smiled, sealing your fate with his wordless grin.",
    "",
    "No more shall such smiles rule Jarslerovia.",
    "You have given the land its sound again.",
    "The decree of quiet is undone, the tongues unbound,",
    "and even the youngest child learns again to ask, to question, to sing.",
    "",
    "Somewhere within the wreckage of the Hall, the shattered voice of Sylepotherove still whispers.",
    "He was never truly a man of flesh, but an idea—",
    "a shadow born when words are feared.",
    "And though you have broken his form, his echo may yet return",
    "in any heart that mistakes silence for peace.",
    "",
    "But you, Owdecamerove, know better.",
    "You have learned that peace is dialogue, not quiet;",
    "that truth is found not in stillness, but in resonance.",
    "So you walk the streets of the reborn city,",
    "and where your footfalls land, voices follow.",
    "",
    "Old banners are torn down, not in rage but in renewal.",
    "Walls once painted with propaganda now bloom with murals of speech—",
    "symbols, letters, faces in mid-expression.",
    "Children trace their fingers through the dust, writing names aloud.",
    "",
    "The marketplace hums again.",
    "Arguments over price and fairness replace the empty drone of obedience.",
    "Even the birds return, filling the morning with multilingual song.",
    "",
    "Yet amid this renewal, your heart is not still.",
    "For freedom, once earned, is a fragile gift.",
    "You have become its guardian, its first speaker and its last defense.",
    "",
    "Travelers from the borders bring news that not all lands have changed.",
    "There are still provinces ruled by quiet lords,",
    "still fortresses where thought is taxed and curiosity forbidden.",
    "You know your journey is not done.",
    "",
    "The people call you hero, liberator, saint of sound—",
    "but you feel only the weight of unfinished speech.",
    "To rebuild a world of words is to risk them again,",
    "to let truth and lie coexist so that understanding may grow between them.",
    "",
    "In the square where you were once displayed for public shaming,",
    "you now raise a monument: not a statue of yourself,",
    "but a simple open book, blank pages fluttering in the wind.",
    "Upon it, any citizen may write their thought.",
    "Already the first lines appear—clumsy, hopeful, unafraid.",
    "",
    "And in that moment you smile, not as the feared, but as the freed.",
    "Your punishment has become your prophecy.",
    "The crime of strong conversation has birthed a nation unafraid to converse.",
    "The revelation once called ‘mental treason’ is now the anthem of rebirth.",
    "",
    "You close your eyes and listen.",
    "Voices fill the horizon.",
    "Not yours alone, but countless others—each a note in a chorus beyond control.",
    "The silence of Jarslerovia has ended.",
    "The era of thought has begun.",
    "",
    "You step away from the ruins, the wind carrying your name softly through the air:",
    "\"Owdecamerove... the Feared no more.\"",
    "",
    "And somewhere, in the far-off hills, a laugh echoes.",
    "Not cruel, not mocking, but free.",
    "",
    "Thus ends the story of Jarslerovia’s last prisoner,",
    "and begins the story of every voice that follows.",
    "",
    "The end!",
    ""
]

creditlog = """Congradulations to...
...YOU! Being the firtst person on earth to complete this game is quite
an accomplishment, and you can definitly brag about it. A massive thanks
to Ollie Runciman, who was the indirect inspiration and incentive for
making this great game. Much credit to him, and also:
  --- DESIGNER...........Jacob Rotella, Maria Rotella, and Little Carter
  --- PROGRAMER..........Jacob Rotella
  --- ILLISTRAITOR.......Jacob Rotella
  --- CREATIVE THOUGHT...Jacob Rotella, Maria Rotella, Little Carter, Sebastian Hanekom, Frank Malcome, and Jeremy Warren
  --- PRODUCER...........Jacob Rotella
"""

passlog = "jac0RN1ous23%from@nu^eLLa"
